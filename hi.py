from fastapi import FastAPI, HTTPException

app = FastAPI()

patients = {
    1: {"id": 1, "name": "Ali", "city": "Hyderabad"},
    2: {"id": 2, "name": "Sara", "city": "Karachi"},
}

messages = []


@app.get("/")
def home():
    return {"status": "server chal raha hai"}


@app.get("/patients/{patient_id}")



@app.post("/messages", status_code=201)
def create_message(payload: dict):
    new_message = {"id": len(messages) + 1, "text": payload["text"]}
    messages.append(new_message)
    return new_message