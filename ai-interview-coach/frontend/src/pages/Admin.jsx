import React, {useState} from 'react'
import axios from 'axios'

export default function Admin(){
  const [file, setFile] = useState(null)
  const upload = async ()=>{
    if(!file) return alert('Choose a file')
    const fd = new FormData(); fd.append('file', file)
    const res = await axios.post('http://localhost:8000/ingest_questions', fd)
    alert('Ingested: ' + res.data.ingested)
  }
  return (
    <div>
      <h2>Admin</h2>
      <p>Upload newline-separated questions (txt)</p>
      <input type='file' onChange={e=>setFile(e.target.files[0])} />
      <button onClick={upload}>Upload</button>
    </div>
  )
}
