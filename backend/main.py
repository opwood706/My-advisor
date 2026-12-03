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

PLANET = {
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

CAPITALS = {
    "한국": "서울",
    "대한민국": "서울",
    "미국": "워싱턴 D.C.",
    "일본": "도쿄",
    "중국": "베이징",
}

PLANET_QUESTION = re.compile(
    r"^\s*"
    r"(수성|금성|지구|화성|목성|토성|천왕성|해왕성)"
    r"(?:\s*(?:는|은))?\s*"
    r"몇\s*번째"
    r"(?:\s*행성)?\s*"
    r"(?:이야|예요|인가요|입니까|인지(?:\s*알려\s*줘)?|알려\s*줘)?"
    r"\s*[?？]?\s*$"
)

CAPITAL_QUESTION = re.compile(
    r"(대한민국|한국|미국|일본|중국)(?:\s*의)?\s*수도"
    r"(?:\s*[는가])?\s*(?:어디(?:야|예요|인가요|입니까|인지\s*알려\s*줘)?|"
    r"뭐(?:야|예요|죠)?|알려\s*줘)?\s*[?!.]*"
)

class Question(BaseModel):
    question: str


@app.post("/chat")
def chat(data: Question):
    text = data.question.strip()

    # 1) 행성 질문
    match = PLANET_QUESTION.fullmatch(text)
    if match:
        planet = match.group(1)
        return {"answer": f"{PLANET[planet]}번째 행성입니다."}

    # 2) 수도 질문
    match = CAPITAL_QUESTION.fullmatch(text)
    if match:
        country = match.group(1)
        return {"answer": f"{CAPITALS[country]}입니다."}

    return {"answer": "해당 정보가 없습니다."}