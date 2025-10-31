import React, { useState } from "react";
import axios from "axios";

export default function Generate(){
  const [title,setTitle] = useState("Đề dự đoán Toán 12");
  const [subject,setSubject] = useState("Toán");
  const [grade,setGrade] = useState("12");
  const [type,setType] = useState("THPT");
  const [msg,setMsg] = useState("");
  const submit = async ()=>{
    setMsg("Đang tạo...");
    const resp = await axios.post("http://localhost:8000/exams/generate", {
      title, subject, grade, type
    });
    setMsg(`Tạo xong ${resp.data.created} đề`);
  }
  return (
    <div className="container">
      <h2 style={{color:'#6ee7b7'}}>Tạo 11 đề dự đoán</h2>
      <div style={{marginTop:'1rem', display:'grid', gap:8, maxWidth:600}}>
        <input value={title} onChange={e=>setTitle(e.target.value)} />
        <input value={subject} onChange={e=>setSubject(e.target.value)} />
        <input value={grade} onChange={e=>setGrade(e.target.value)} />
        <input value={type} onChange={e=>setType(e.target.value)} />
        <button className="button" onClick={submit}>Tạo</button>
        <div style={{color:'#9ca3af'}}>{msg}</div>
      </div>
    </div>
  )
}