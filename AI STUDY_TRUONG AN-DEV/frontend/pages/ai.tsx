import React, { useState } from "react";
import axios from "axios";

export default function AIPage(){
  const [q,setQ] = useState("");
  const [ans,setAns] = useState("");
  const solve = async ()=>{
    setAns("Đang hỏi AI...");
    const r = await axios.post("http://localhost:8000/ai/solve", {question: q});
    setAns(r.data.answer);
  }
  return (
    <div className="container">
      <h2 style={{color:'#6ee7b7'}}>AI Solver</h2>
      <textarea rows={6} style={{width:'100%'}} value={q} onChange={e=>setQ(e.target.value)} />
      <div style={{marginTop:8}}>
        <button className="button" onClick={solve}>Giải</button>
      </div>
      <pre style={{background:'#071018', padding:12, marginTop:12}}>{ans}</pre>
    </div>
  )
}