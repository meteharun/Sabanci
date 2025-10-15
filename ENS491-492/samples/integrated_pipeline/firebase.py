import os
import uuid
from dotenv import load_dotenv
import pyrebase
import requests

load_dotenv()

firebase_config = {
  "apiKey": os.getenv("FB_API_KEY"),
  "authDomain": "cumadokuzon.firebaseapp.com",
  "projectId": "cumadokuzon",
  "storageBucket": "cumadokuzon.appspot.com",
  "messagingSenderId": "544283031115",
  "appId": "1:544283031115:web:ebd179e4a4727a56453fce",
  "measurementId": "G-6DZXHFB53K",
  "databaseURL": "",
  "serviceAccount": {
    "type": "service_account",
    "project_id": "cumadokuzon",
    "private_key_id": os.getenv("FB_PRIVATE_ID"),
    "private_key": f"-----BEGIN PRIVATE KEY-----\n{os.getenv('FB_PRIVATE')}\n-----END PRIVATE KEY-----\n",
    "client_email": "firebase-adminsdk-drfa7@cumadokuzon.iam.gserviceaccount.com",
    "client_id": os.getenv("FB_CLIENT_ID"),
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
    "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/firebase-adminsdk-drfa7%40cumadokuzon.iam.gserviceaccount.com",
    "universe_domain": "googleapis.com"
    }
}

def upload2FirebaseAndGetLink(dalle_link):

    firebase = pyrebase.initialize_app(firebase_config)
    storage = firebase.storage()
    unique_identifier = uuid.uuid4()
    data = requests.get(dalle_link).content
    try:
        storage.child(f"side/{unique_identifier}.jpg").put(data, content_type="image/jpg")
    except:
        print("Something went wrong while uploading!")
        
    try:
        photo_url = storage.child(f"side/{unique_identifier}.jpg").get_url(None)
    except Exception as e:
        photo_url = None
    return photo_url