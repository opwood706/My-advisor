import re

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5173", "http://localhost:5173"],
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)

planets = {
    "수성": 1,
    "금성": 2,
    "지구": 3,
    "화성": 4,
    "목성": 5,
    "토성": 6,
    "천왕성": 7,
    "해왕성": 8
}

# '지구는 몇번째 행성이야?'와 같은 짧은 질문 형식만 받습니다.


PLANET_QUESTION = re.compile(
    r"^\s*"
    r"(수성|금성|지구|화성|목성|토성|천왕성|해왕성)"
    r"(?:\s*(?:는|은))?\s*"
    r"몇\s*번째"
    r"(?:\s*행성)?\s*"
    r"(?:이야|예요|인가요|입니까|인지(?:\s*알려\s*줘)?|알려\s*줘)?"
    r"\s*[?？]?\s*$"
)


class Question(BaseModel):
    question: str


@app.post("/chat")
def chat(data: Question):
    match = PLANET_QUESTION.fullmatch(data.question.strip())
    if match:
        planet = match.group(1)
        return {"answer": f"{planets[planet]}번째 행성입니다."}
    

    return {"answer": "해당 정보가 없습니다."}