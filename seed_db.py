import pymongo
from faker import Faker
import random

# Setup
fake = Faker()
client = pymongo.MongoClient("mongodb://localhost:27017/")
db = client["safeguard_db"]
collection = db["medical_records"]

def generate_medical_data(n=50):
    records = []
    for _ in range(n):
        record = {
            "patient_name": fake.name(),
            "age": random.randint(18, 90),
            "diagnosis": random.choice(["Hypertension", "Type 2 Diabetes", "Asthma", "Migraine", "Post-Op Recovery"]),
            "treatment": fake.sentence(),
            "raw_text": f"Patient {fake.name()} was seen for {fake.word()} symptoms. Prescribed {fake.word()}.",
            "timestamp": fake.date_time_this_year()
        }
        records.append(record)
    
    collection.insert_many(records)
    print(f"Successfully injected {n} medical records into MongoDB!")

if __name__ == "__main__":
    generate_medical_data(50)