import React, { useState } from "react";
import axios from "axios";

export default function OCRPage(){
  const [file, setFile] = useState<File|null>(null);
  const [result, setResult] = useState("");
  const upload = async ()=>{
    if(!file) return;
    const fd = new FormData();
    fd.append("file", file);
    const r = await axios.post("http://localhost:8000/ocr/upload", fd, { headers: {'Content-Type': 'multipart/form-data'}});
    setResult(r.data.ocr_text);
  }
  return (
    <div className="container">
      <h2 style={{color:'#6ee7b7'}}>OCR Upload</h2>
      <input type="file" accept="image/*" onChange={(e)=>setFile(e.target.files?.[0] ?? null)} />
      <div style={{marginTop:8}}>
        <button className="button" onClick={upload}>Upload và OCR</button>
      </div>
      <pre style={{background:'#071018', padding:12, marginTop:12}}>{result}</pre>
    </div>
  )
}