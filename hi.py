import requests

BASE_URL = "http://127.0.0.1:8000"

home = requests.get(f"{BASE_URL}/", timeout=10)
print("1)", home.status_code, home.json())

patient = requests.get(f"{BASE_URL}/patients/1", timeout=10)
print("2)", patient.status_code, patient.json())

missing = requests.get(f"{BASE_URL}/patients/99", timeout=10)
print("3)", missing.status_code, missing.json())

created = requests.post(
    f"{BASE_URL}/messages",
    json={"text": "Kal 5 baje appointment chahiye"},
    timeout=10,
)
print("4)", created.status_code, created.json())