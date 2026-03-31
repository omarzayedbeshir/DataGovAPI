import json
import csv
import sys
import os
import re
from datetime import datetime

def parse_date(value):
    if not value:
        return ""
    value = str(value).strip()
    for fmt in ("%Y-%m-%dT%H:%M:%S.%f", "%Y-%m-%dT%H:%M:%S",
                "%Y-%m-%d", "%m/%d/%Y", "%Y"):
        try:
            return datetime.strptime(value, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    return ""

def get_extra(extras_list, key):
    for item in (extras_list or []):
        if item.get("key") == key:
            v = item.get("value", "")
            if isinstance(v, list):
                return ";".join(str(x) for x in v)
            return str(v) if v is not None else ""
    return ""

def normalise_email(email):
    return (email or "").strip().lower()

def extract(json_paths, output_dir="."):
    publishers   = {}
    maintainers  = {}
    datasets     = []
    dataset_tags = []
    dataset_topics = []
    files        = []

    seen_dataset_uuids = set()

    for path in json_paths:
        print(f"  Reading {path} …")
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)

        if isinstance(data, list):
            records = data
        elif isinstance(data, dict):
            records = data.get("results", data.get("datasets", [data]))
        else:
            continue

        for rec in records:
            uuid = (rec.get("id") or "").strip()
            if not uuid or uuid in seen_dataset_uuids:
                continue
            seen_dataset_uuids.add(uuid)

            extras = rec.get("extras", [])
            org    = rec.get("organization") or {}

            pub_name  = org.get("title") or get_extra(extras, "publisher") or ""
            pub_email = normalise_email(rec.get("maintainer_email") or "")

            norm_pub  = normalise_email(pub_email)
            if norm_pub not in publishers:
                publishers[norm_pub] = {
                    "EmailAddress":      pub_email,
                    "Name":              pub_name,
                    "Description":       org.get("description") or "",
                    "OrganizationType":  org.get("type") or "",
                }

            maint_raw   = rec.get("maintainer") or ""
            maint_email = normalise_email(rec.get("maintainer_email") or "")
            if not maint_email and maint_raw:
                slug = re.sub(r"[^a-z0-9]+", ".", maint_raw.lower()).strip(".")
                maint_email = f"{slug}@maintainer.placeholder.invalid"
            if maint_email and maint_email not in maintainers:
                maintainers[maint_email] = {
                    "EmailAddress": maint_email,
                    "Name":         maint_raw,
                }

            datasets.append({
                "UUID":                     uuid,
                "Identifier":               get_extra(extras, "identifier"),
                "Name":                     (rec.get("title") or "").strip(),
                "Description":              (rec.get("notes") or "").strip(),
                "Category":                 "",          # populated from groups below
                "BureauCode":               get_extra(extras, "bureauCode"),
                "FirstPublished":           parse_date(get_extra(extras, "issued")),
                "SourceHash":               get_extra(extras, "source_hash"),
                "LastModified":             parse_date(get_extra(extras, "modified")),
                "MetadataCatalogID":        get_extra(extras, "catalog_@id"),
                "SourceSchemaVersion":      get_extra(extras, "source_schema_version"),
                "CatalogDescribedby":       get_extra(extras, "catalog_describedBy"),
                "HarvestObjectID":          get_extra(extras, "harvest_object_id"),
                "HarvestSourceID":          get_extra(extras, "harvest_source_id"),
                "AccessLevel":              get_extra(extras, "accessLevel"),
                "MetadataSource":           get_extra(extras, "publisher"),
                "License":                  rec.get("license_title") or rec.get("license_id") or "",
                "SchemaVersion":            get_extra(extras, "catalog_conformsTo"),
                "HomepageURL":              rec.get("url") or "",
                "MetadataCreationDate":     parse_date(rec.get("metadata_created")),
                "HarvestSourceTitle":       get_extra(extras, "harvest_source_title"),
                "HarvestSourceLink":        "",          # not present in this schema
                "MetadataUpdateDate":       parse_date(rec.get("metadata_modified")),
                "SourceDatajsonIdentifier": get_extra(extras, "source_datajson_identifier"),
                "ProgramCode":              get_extra(extras, "programCode"),
                "MetadataContext":          get_extra(extras, "catalog_@context"),
                "MaintainerEmailAddress":   maint_email,
                "PublisherEmailAddress":    norm_pub,
            })

            # Category from groups
            for grp in (rec.get("groups") or []):
                title = grp.get("title") or grp.get("name") or ""
                if title:
                    datasets[-1]["Category"] = title
                    break

            for tag in (rec.get("tags") or []):
                tag_name = (tag.get("display_name") or tag.get("name") or "").strip()
                if tag_name:
                    dataset_tags.append({"DatasetUUID": uuid, "Tag": tag_name})

            theme = get_extra(extras, "theme") or get_extra(extras, "topic_category")
            if theme:
                for t in theme.split(";"):
                    t = t.strip()
                    if t:
                        dataset_topics.append({"DatasetUUID": uuid, "Topic": t})

            for res in (rec.get("resources") or []):
                link = (res.get("url") or "").strip()
                fmt  = (res.get("format") or "").strip()
                if link and fmt:
                    files.append({
                        "Link":        link,
                        "Format":      fmt,
                        "DatasetUUID": uuid,
                    })

    os.makedirs(output_dir, exist_ok=True)

    def write_csv(filename, fieldnames, rows):
        path = os.path.join(output_dir, filename)
        with open(path, "w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=fieldnames,
                                    extrasaction="ignore")
            writer.writeheader()
            writer.writerows(rows)
        print(f"  DONE  {filename:40s}  ({len(rows):,} rows)")

    print("\nWriting CSV files …")

    write_csv("publisher.csv",
              ["EmailAddress", "Name", "Description", "OrganizationType"],
              list(publishers.values()))

    write_csv("maintainer.csv",
              ["EmailAddress", "Name"],
              list(maintainers.values()))

    write_csv("dataset.csv",
              ["UUID","Identifier","Name","Description","Category",
               "BureauCode","FirstPublished","SourceHash","LastModified",
               "MetadataCatalogID","SourceSchemaVersion","CatalogDescribedby",
               "HarvestObjectID","HarvestSourceID","AccessLevel",
               "MetadataSource","License","SchemaVersion","HomepageURL",
               "MetadataCreationDate","HarvestSourceTitle","HarvestSourceLink",
               "MetadataUpdateDate","SourceDatajsonIdentifier","ProgramCode",
               "MetadataContext","MaintainerEmailAddress","PublisherEmailAddress"],
              datasets)

    write_csv("dataset_tags.csv",
              ["DatasetUUID", "Tag"],
              dataset_tags)

    write_csv("dataset_topics.csv",
              ["DatasetUUID", "Topic"],
              dataset_topics)

    write_csv("file.csv",
              ["Link", "Format", "DatasetUUID"],
              files)

    print("\nDone.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python parser.py file1.json [file2.json ...] [--out OUTPUT_DIR]")
        sys.exit(1)

    args = sys.argv[1:]
    out_dir = "csv_output"
    json_files = []
    i = 0
    while i < len(args):
        if args[i] == "--out" and i + 1 < len(args):
            out_dir = args[i + 1]
            i += 2
        else:
            json_files.append(args[i])
            i += 1

    if not json_files:
        print("ERROR: no JSON files specified.")
        sys.exit(1)

    for f in json_files:
        if not os.path.exists(f):
            print(f"ERROR: file not found – {f}")
            sys.exit(1)

    print(f"Processing {len(json_files)} file(s) → output dir: {out_dir}\n")
    extract(json_files, out_dir)
