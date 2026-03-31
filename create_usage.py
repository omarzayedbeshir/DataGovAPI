import csv
import random

emails = [
    "laura.ali47@yahoo.com",
    "aiden.kowalski16@yahoo.com",
    "mohamed.singh34@protonmail.com",
    "aiden.tanaka24@yahoo.com",
    "aiden.park43@icloud.com",
    "aiden.jones77@yahoo.com",
    "raj.reyes25@gmail.com",
    "jun.lee17@protonmail.com",
    "sofia.smith28@icloud.com",
    "ivan.dubois86@gmail.com",
    "james.martin19@icloud.com",
    "mason.singh73@yahoo.com",
    "ali.jones52@gmail.com",
    "mei.ali9@icloud.com",
    "mia.thomas17@icloud.com",
    "mei.park33@outlook.com",
    "ali.park89@hotmail.com",
    "leila.kim48@icloud.com",
    "logan.walker67@outlook.com",
    "fatima.nkosi32@protonmail.com",
    "amara.jackson42@icloud.com",
    "zoe.moreno11@outlook.com",
    "zoe.reyes37@hotmail.com",
    "jackson.white69@icloud.com",
    "leila.davis31@outlook.com",
    "mia.walker14@protonmail.com",
    "nina.thomas44@yahoo.com",
    "sara.martin51@icloud.com",
    "ali.lee15@hotmail.com"
]

dataset_uuids = [
    "976ba379-f7ed-4960-a324-eb89b2ffa7a9",
    "844dbad1-ee1e-44b8-9799-34cb7ed24640",
    "76295ca9-bb8b-42ba-806b-a18b38054ce2",
    "cabfade2-406b-474a-8def-972ec2bce73d",
    "475c58eb-4302-4fd7-9991-de5243ff9138",
    "694609f9-efa2-4cc6-ac94-acf083cf57b7",
    "4ec38947-b055-4083-b344-75274322fade",
    "2eb5b083-2b33-466c-90dc-dc1ebd844ed8",
    "38aac441-ad72-4fe3-a6e6-c259e0c1e4d6",
    "c08c24f0-2b71-4f5b-b688-c97e8d19c72a",
    "8d3d5303-f16d-4963-b1b9-c6038c21bb90",
    "a1cbf6e9-6a08-4288-8b6b-a3c5666b7c2d",
    "a7ea74cb-075f-42ab-a267-6c105d7e7563",
    "9b8c4f87-15a5-40a3-ac82-cd637e3535c4",
    "f468fe8a-a319-464f-9374-f77128ffc9dc",
    "552b53d9-bbb9-4e76-a1ca-22854538a018",
    "96223bb8-ac6d-4168-a367-1f817f29d0f9",
    "cbe250b2-f7fd-48a5-9b6e-69fdf9350c9c",
    "f9880479-bf5c-477c-ba8e-0651a0e054a5",
    "cb6a67f2-7211-4f6e-addf-0ccb4ac14d47",
    "6291b7de-330d-40e9-ad0e-a8aa4082dfe8",
    "80762abe-70fb-43f8-9961-0a351fec6cd5",
    "d76c7561-286d-4aae-b1c5-40f452f12645",
    "07f079ea-4c60-4528-a61b-f5e815ef77cb",
    "b76307fd-e13d-47aa-8e58-aa0cf781bfca",
    "77b88dc7-5411-4287-8d5e-f14ad4c84f00",
    "b2625d08-2053-472a-a974-b54fbfe79f6f",
    "8eba9676-2567-425c-93dd-69d64fe9514b",
    "261f90d6-f7c8-4f58-bdd5-f608346a6f92",
    "656e0b2d-60f1-49e8-a3a7-073602d441a2",
    "32d6b5c0-3a74-43eb-81e7-db31b6761110",
    "67bb074c-c8d3-46ea-90d2-76fceb290094",
    "f2e604c6-9c1e-4271-bdbb-f1f60ad06a16",
    "b7d32a1d-ee45-4a49-b161-682a34013f01",
    "d116bada-cf00-489f-bf4c-397ff2c90a84",
    "2d0e242c-88f0-43de-b6c5-da9b9d88864f",
    "246b5bd1-dd66-41bf-8fd5-7b9a7e0e27f9",
    "8f51a658-e9e2-4c93-ba15-7be91a95c29f",
    "16a728af-1d3a-4bf4-8f93-9a762763a36f",
    "8254e8fd-12e8-4e5f-8a6c-6f7b3c12d089",
    "60b6d639-efd1-4f44-b2af-1f678b0897bc",
    "0a0ee78b-7b5e-4aed-a7e4-ef8c853b3d67",
    "ca563a3b-df6c-4836-8085-3ee30d3e01f6",
    "38c0e8e8-a26f-4321-ad66-08300904af2a",
    "37629409-f9b7-4438-9bc7-0ceb97e842ba",
    "f5899dc6-c712-43ac-a368-f7f4feda20aa",
    "29aa21ae-b135-4227-9db6-6dd283715900",
    "37110cca-9d46-4b5e-9bc2-0e938ae4f980",
    "71b27167-9c74-4895-9750-bb8bc7af3e1c",
    "088a2b07-ca7d-4a44-b0da-f575a22d7fdb",
    "6288460b-9c4a-4006-bde4-2d2720a886e1",
    "8cd12963-5461-441d-83ca-a874d92a6187",
    "fcdafb83-7bb4-4f3e-a4e0-e4109b6f21e7"
]

categories = ["analytics", "machine learning", "field research"]

num_projects = 500

# Generate projects.csv
with open("csv_output/projects.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["UserEmailAddress", "Name", "Category"])
    for i in range(1, num_projects + 1):
        email = random.choice(emails)
        project_name = f"Project_{i}"
        category = random.choice(categories)
        writer.writerow([email, project_name, category])

# Generate project_datasets.csv
with open("csv_output/project_datasets.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["UserEmailAddress", "ProjectName", "DatasetUUID"])
    
    # Read projects back
    with open("csv_output/projects.csv", newline="") as pf:
        reader = csv.DictReader(pf)
        for row in reader:
            email = row["UserEmailAddress"]
            project_name = row["Name"]
            linked_uuids = random.sample(dataset_uuids, k=random.randint(1, min(5, len(dataset_uuids))))
            for ds in linked_uuids:
                writer.writerow([email, project_name, ds])

print("CSV files generated: projects.csv and project_datasets.csv")
