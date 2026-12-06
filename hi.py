from fastapi import FastAPI, HTTPException

app = FastAPI()

# pract 1: normalize input text before processing
def normalize_text(text: str) -> str:
    return " ".join(text.casefold().split())


patients = {
    1: {"id": 1, "name": "Ali", "city": "Hyderabad"},
    2: {"id": 2, "name": "Sara", "city": "Karachi"},
}

messages = []


@app.get("/")
def home():
    return {"status": "server chal raha hai"}


@app.get("/patients/{patient_id}")
def get_patient(patient_id: int):
    patient = patients.get(patient_id)
    if patient is None:
        raise HTTPException(status_code=404, detail="Patient nahi mila")
    return patient



@app.post("/messages", status_code=201)
def create_message(payload: dict):
    new_message = {"id": len(messages) + 1, "text": payload["text"]}
    messages.append(new_message)
    return new_message