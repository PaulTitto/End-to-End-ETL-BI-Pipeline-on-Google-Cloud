import csv
import string
import random
from faker import Faker
from google.cloud import storage

num_employees = 10
fake = Faker()
password_char = string.ascii_letters + string.digits + '!'

filenames = [
    'first_name', 'last_name', 'job_title', 'department', 'email',
    'address', 'phone_number', 'salary', 'password'
]

def remove_commas(text):
    """Replace commas with spaces to avoid breaking CSV columns."""
    return text.replace(',', ' ') if text else text

def upload_to_gcs(bucket_name, object_name, file_path):
    try:
        storage_client = storage.Client(project='data-eng')
        bucket = storage_client.bucket(bucket_name)
        blob = bucket.blob(object_name)
        blob.upload_from_filename(file_path)
        print(f"Successfully uploaded {file_path} to {bucket_name}")
    except Exception as e:
        print(f"Failed to upload: {e}")

if __name__ == '__main__':
    with open("employees.csv", 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=filenames, quoting=csv.QUOTE_NONE)
        writer.writeheader()
        for _ in range(num_employees):
            writer.writerow({
                "first_name": remove_commas(fake.first_name()),
                "last_name": remove_commas(fake.last_name()),
                "job_title": remove_commas(fake.job()),
                "department": remove_commas(fake.bs().capitalize()),
                "email": remove_commas(fake.email()),
                "address": remove_commas(fake.address().replace('\n', ' ')),
                "phone_number": remove_commas(fake.phone_number()),
                "salary": fake.random_number(digits=5),
                "password": "".join(random.choice(password_char) for _ in range(8)),
            })

    bucket_name = "dabucket-jkt"
    object_name = "employees.csv"
    file_path = "employees.csv"

    upload_to_gcs(bucket_name, object_name, file_path)