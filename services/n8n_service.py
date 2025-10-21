from dotenv import load_dotenv
import requests, os

load_dotenv()

N8N_WEBHOOK = os.getenv("N8N_WEBHOOK_URL")

def trigger_n8n(data):
    try:
        res = requests.post(N8N_WEBHOOK, json=data, timeout=5)
        print("Webhook enviado:", res.status_code)
    except Exception as e:
        print("Error enviando a n8n:", e)
