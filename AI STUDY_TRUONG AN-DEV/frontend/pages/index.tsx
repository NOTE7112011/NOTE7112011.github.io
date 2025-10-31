import React from 'react'
import Link from 'next/link'

export default function Home() {
  return (
    <div className="container">
      <header style={{display:'flex', justifyContent: 'space-between', alignItems: 'center'}}>
        <h1 style={{color:'#6ee7b7'}}>EduExam AI - MVP</h1>
        <div>
          <a className="button" href="http://localhost:8000/auth/google/login">Login with Google</a>
        </div>
      </header>

      <main style={{marginTop: '2rem'}}>
        <p>Welcome to the EduExam AI MVP. Use menus below to test features.</p>

        <div style={{display:'flex', gap: '1rem', marginTop: '1rem'}}>
          <Link href="/exams"><a className="button">Exams</a></Link>
          <Link href="/exams/generate"><a className="button">Generate Exams</a></Link>
          <Link href="/ocr"><a className="button">OCR Upload</a></Link>
          <Link href="/ai"><a className="button">AI Solver</a></Link>
          <Link href="/matches"><a className="button">Matches</a></Link>
        </div>
      </main>
    </div>
  )
}