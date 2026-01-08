import pyrebase
from dotenv import load_dotenv
import os

load_dotenv()

config = {
    "apiKey": os.getenv("AIzaSyBtHpLmfgWOnB45h92zlBzVoEz33-9Cfiw"),
    "authDomain": os.getenv("tanmay-69ad1.firebaseapp.com"),
    "databaseURL": os.getenv("AIzaSyARYT2BWrx2G44QbDhOJgeMPtp-Nvrs2kg"),
    "projectId": os.getenv("tanmay-69ad1"),
    "storageBucket": os.getenv("tanmay-69ad1.firebasestorage.app"),
    "messagingSenderId": os.getenv("700170585387"),
    "appId": os.getenv("FIREBASE_APP_ID"),
}

firebase = pyrebase.initialize_app(config)
auth = firebase.auth()


def register(email, password):
    try:
        auth.create_user_with_email_and_password(email, password)
        return "success"
    except Exception as e:
        print(f"Error: {e}")
        return "failure"

def login(email, password):
    try:
        auth.sign_in_with_email_and_password(email, password)
        return "success"
    except Exception as e:
        print(f"Error: {e}")
        return "failure"
