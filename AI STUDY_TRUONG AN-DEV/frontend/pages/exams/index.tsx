import React, { useEffect, useState } from "react";
import axios from "axios";
export default function Exams(){
  const [exams, setExams] = useState<any[]>([]);
  useEffect(()=>{
    axios.get("http://localhost:8000/exams").then(r=>setExams(r.data));
  },[]);
  return (
    <div className="container">
      <h2 style={{color:'#6ee7b7'}}>Danh sách đề</h2>
      <div style={{marginTop:'1rem'}}>
        {exams.length === 0 && <div>Không có đề. Hãy tạo đề thử</div>}
        {exams.map(e=>(
          <div key={e.id} style={{background:'#071018', padding:'1rem', marginBottom:'0.75rem', borderRadius:8}}>
            <h3>{e.title} <small style={{color:'#9ca3af'}}>({e.subject} - {e.grade})</small></h3>
            <p style={{color:'#9ca3af'}}>Tạo: {new Date(e.created_at).toLocaleString()}</p>
          </div>
        ))}
      </div>
    </div>
  );
}