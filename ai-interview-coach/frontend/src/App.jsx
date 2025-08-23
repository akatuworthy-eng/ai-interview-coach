import React from 'react'
import Practice from './pages/Practice'
import Admin from './pages/Admin'

export default function App(){
  return (
    <div style={{padding:20}}>
      <h1>AI Interview Coach</h1>
      <div style={{display:'flex', gap:20}}>
        <div style={{flex:1}}><Practice/></div>
        <div style={{width:420}}><Admin/></div>
      </div>
    </div>
  )
}
