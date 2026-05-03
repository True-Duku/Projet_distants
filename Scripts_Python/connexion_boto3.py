import os
from dotenv import load_dotenv
import boto3
from boto3.s3.transfer import TransferConfig

# Charger les variables du fichier .env
load_dotenv()

ACCESS_KEY = os.getenv("AWS_ACCESS_KEY_ID")
SECRET_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
ENDPOINT_URL = os.getenv("ENDPOINT_URL")
BUCKET_NAME = os.getenv("BUCKET_NAME")

FILE_PATH = os.getenv("FILE_PATH")
OBJECT_NAME = os.getenv("OBJECT_NAME")

config = TransferConfig(
    multipart_threshold=10 * 1024 * 1024,
    multipart_chunksize=5 * 1024 * 1024,
    max_concurrency=1,
    use_threads=True
)

s3 = boto3.client(
    's3',
    endpoint_url=ENDPOINT_URL,
    aws_access_key_id=ACCESS_KEY,
    aws_secret_access_key=SECRET_KEY,
    region_name='fr-par'
)

def upload_file():
    try:
        print(f"Début de l'upload de {FILE_PATH}...")
        s3.upload_file(
            FILE_PATH,
            BUCKET_NAME,
            OBJECT_NAME,
            Config=config,
            ExtraArgs={'ACL': 'public-read'}
        )
        print("✅ Upload réussi et fichier rendu public !")
    except Exception as e:
        print(f"❌ Erreur : {e}")

if __name__ == "__main__":
    upload_file()
