import React, {useState} from 'react'
import axios from 'axios'

export default function Practice(){
  const [question, setQuestion] = useState('');
  const [answer, setAnswer] = useState('');
  const [result, setResult] = useState(null);

  const fetchQuestion = async ()=>{
    const res = await axios.post('http://localhost:8000/start', {role:'software engineer', level:'junior'})
    setQuestion(res.data.question)
    setResult(null)
  }
  const sendAnswer = async ()=>{
    const res = await axios.post('http://localhost:8000/score', {question, answer})
    setResult(res.data)
  }

  return (
    <div>
      <h2>Practice</h2>
      <button onClick={fetchQuestion}>Get Question</button>
      {question && (
        <div>
          <p><strong>Q:</strong> {question}</p>
          <textarea value={answer} onChange={e=>setAnswer(e.target.value)} rows={6} style={{width:'100%'}} />
          <button onClick={sendAnswer}>Submit Answer</button>
        </div>
      )}
      {result && (
        <div style={{marginTop:10}}>
          <h3>Score: {result.score}</h3>
          <pre>{JSON.stringify(result.breakdown,null,2)}</pre>
          <p><strong>Suggestions:</strong> {result.suggestions}</p>
        </div>
      )}
    </div>
  )
}
