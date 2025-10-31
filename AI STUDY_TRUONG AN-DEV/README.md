```markdown
# EduExam AI — Phase 1 (MVP)

Mono-repo: frontend (Next.js + TypeScript) + backend (FastAPI)

Features included:
- Google OAuth skeleton (whitelist admin emails)
- Role-based users: admin, teacher, student
- Basic exam generator: create 11 predicted exams (rule-based)
- Store exams, questions, submissions in DB
- Upload image for OCR (Tesseract) and simple grading
- Chat solver endpoint (OpenAI or mock)
- Basic match/duel session creation
- Export exam HTML -> PDF via wkhtmltopdf
- Dark theme (black + light green/blue) via Tailwind

Prerequisites:
- Docker & Docker Compose
- (Optional for production) PostgreSQL and managed S3
- Google OAuth client ID & secret
- (Optional) OPENAI_API_KEY

Quick start (development / local):
1. Copy env template:
   cp .env.example .env
   Edit .env: set GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, SECRET_KEY, ADMIN_WHITELIST (comma separated), OPENAI_API_KEY (optional)

2. Build and run:
   docker-compose up --build

3. Frontend: http://localhost:3000
   Backend API: http://localhost:8000/docs (FastAPI interactive docs)

Notes:
- SQLite is used by default (db.sqlite). For Postgres, edit docker-compose to enable postgres and set DATABASE_URL in .env to postgres://...
- Tesseract is used in backend via pytesseract; the Dockerfile installs tesseract.
- wkhtmltopdf container is provided to generate PDFs from rendered HTML.

Project layout:
- backend/ : FastAPI app
- frontend/ : Next.js app
- docker-compose.yml : orchestrates services
- infra/ : helper scripts (seed, migrations)
- README.md : this file

Admin whitelist:
- truonganhoang21@gmail.com
- truonganhoang66@gmail.com

If you want me to:
- add production-ready k8s manifests,
- enable Postgres + S3 + Pinecone vector DB integration,
- integrate Math OCR (Mathpix),
- add fine-grained RAG pipelines,
tell me and I will continue Phase 2.
