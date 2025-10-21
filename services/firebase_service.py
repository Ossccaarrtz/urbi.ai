from dotenv import load_dotenv
import firebase_admin
from firebase_admin import credentials, firestore, storage
import os

load_dotenv()

if not firebase_admin._apps:
    cred = credentials.Certificate("firebase-key.json")
    firebase_admin.initialize_app(cred, {
        'storageBucket': os.getenv("FIREBASE_BUCKET")
    })

db = firestore.client()

def get_zonas():
    zonas = db.collection("zonas").stream()
    return [doc.to_dict() for doc in zonas]

def save_simulacion(data):
    db.collection("simulaciones").add(data)
