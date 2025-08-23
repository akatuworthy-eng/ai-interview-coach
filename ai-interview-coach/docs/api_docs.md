# API Documentation - AI Interview Coach

## POST /ingest_questions
Upload a newline-separated txt file of questions. Returns count ingested.

## POST /start
Body: { role: 'software engineer', level: 'junior' }
Returns: { question: string }

## POST /score
Body: { question: string, answer: string }
Returns: { score: int, breakdown: {...}, suggestions: string }
