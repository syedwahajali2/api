from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


class ClassifyRequest(BaseModel):
    text: str


class BatchClassifyRequest(BaseModel):
    texts: list[str]


class EvaluationExample(BaseModel):
    text: str
    expected_intent: str


class EvaluationRequest(BaseModel):
    examples: list[EvaluationExample] = Field(min_length=1)


class IntentFeedback(BaseModel):
    predicted_intent: str
    corrected_intent: str


# pract 1: normalize input text before processing
def normalize_text(text: str) -> str:
    return " ".join(text.casefold().split())


# pract 2: create a small rule-based intent baseline
class IntentClassifier:
    keywords = {
        "book_appointment": ("appointment", "book a visit"),
        "cancel_appointment": ("cancel", "reschedule"),
        "greeting": ("hello", "hi", "hey"),
    }

    def predict(self, text: str) -> str:
        normalized = normalize_text(text)
        for intent, phrases in self.keywords.items():
            if any(phrase in normalized for phrase in phrases):
                return intent
        return "other"

    def predict_with_confidence(self, text: str) -> tuple[str, float]:
        intent = self.predict(text)
        confidence = 0.9 if intent != "other" else 0.4
        return intent, confidence


classifier = IntentClassifier()


patients = {
    1: {"id": 1, "name": "Ali", "city": "Hyderabad"},
    2: {"id": 2, "name": "Sara", "city": "Karachi"},
}

messages = []
feedback_counts: dict[tuple[str, str], int] = {}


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


# pract 3: expose the classifier through an API route
@app.post("/classify")
def classify(payload: ClassifyRequest):
    intent, confidence = classifier.predict_with_confidence(payload.text)
    return {"intent": intent, "confidence": confidence}


# pract 6: classify multiple texts in one request
@app.post("/classify/batch")
def classify_batch(payload: BatchClassifyRequest):
    results = []
    for text in payload.texts:
        intent, confidence = classifier.predict_with_confidence(text)
        results.append({"text": text, "intent": intent, "confidence": confidence})
    return {"results": results}


# pract 7: measure classifier accuracy on labeled examples
@app.post("/evaluate")
def evaluate_classifier(payload: EvaluationRequest):
    correct = sum(
        classifier.predict(example.text) == example.expected_intent
        for example in payload.examples
    )
    total = len(payload.examples)
    return {"accuracy": correct / total, "correct": correct, "total": total}


# pract 8: record intent corrections without retaining user text
@app.post("/feedback")
def record_feedback(payload: IntentFeedback):
    key = (payload.predicted_intent, payload.corrected_intent)
    feedback_counts[key] = feedback_counts.get(key, 0) + 1
    return {"recorded": True, "count": feedback_counts[key]}


# pract 9: inspect basic token statistics before model input
@app.post("/text/stats")
def text_stats(payload: ClassifyRequest):
    tokens = normalize_text(payload.text).split()
    return {
        "character_count": len(payload.text),
        "word_count": len(tokens),
        "unique_word_count": len(set(tokens)),
    }


# pract 10: expose model metadata for clients and monitoring
@app.get("/model/info")
def model_info():
    return {
        "name": "intent-classifier",
        "version": "rule-based-v1",
        "method": "keyword matching",
        "intents": [*classifier.keywords, "other"],
    }