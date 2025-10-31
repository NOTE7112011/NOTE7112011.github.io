import React, { useState } from "react";
import axios from "axios";

export default function Matches(){
  const [title,setTitle] = useState("Đấu đối kháng mẫu");
  const [examId,setExamId] = useState("");
  const [participants,setParticipants] = useState("");
  const [msg,setMsg] = useState("");
  const create = async ()=>{
    const resp = await axios.post("http://localhost:8000/matches/create", {
      title, exam_id: Number(examId), participants: participants.split(",").map(x=>x.trim())
    });
    setMsg("Đã tạo: " + resp.data.title);
  }
  return (
    <div className="container">
      <h2 style={{color:'#6ee7b7'}}>Match / Duel</h2>
      <input value={title} onChange={e=>setTitle(e.target.value)} />
      <input value={examId} onChange={e=>setExamId(e.target.value)} placeholder="exam id" />
      <input value={participants} onChange={e=>setParticipants(e.target.value)} placeholder="emails comma separated" />
      <div style={{marginTop:8}}>
        <button className="button" onClick={create}>Tạo match</button>
      </div>
      <div style={{marginTop:8, color:'#9ca3af'}}>{msg}</div>
    </div>
  )
}