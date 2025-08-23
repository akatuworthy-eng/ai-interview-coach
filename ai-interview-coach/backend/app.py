from fastapi import FastAPI, UploadFile, File, Form
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from interview import start_interview, score_answer, ingest_questions

app = FastAPI(title="AI Interview Coach API")
app.add_middleware(CORSMiddleware, allow_origins=['*'], allow_methods=['*'], allow_headers=['*'])

class QuestionIn(BaseModel):
    role: str
    level: str = "junior"

@app.post('/ingest_questions')
async def ingest(file: UploadFile = File(...)):
    contents = await file.read()
    # naive: treat uploaded text file as newline-separated questions
    text = contents.decode('utf-8')
    count = ingest_questions(text.splitlines())
    return {"status":"ok","ingested":count}

@app.post('/start')
async def start(payload: QuestionIn):
    q = start_interview(payload.role, payload.level)
    return {"question": q}

class AnswerIn(BaseModel):
    question: str
    answer: str

@app.post('/score')
async def score(a: AnswerIn):
    result = score_answer(a.question, a.answer)
    return result

if __name__ == '__main__':
    uvicorn.run('app:app', host='0.0.0.0', port=8000, reload=True)
