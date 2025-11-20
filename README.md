# 📧 Email Productivity Agent

Production-ready AI-powered email management system with React frontend and FastAPI backend.

![Version](https://img.shields.io/badge/version-2.0.0-blue)
![React](https://img.shields.io/badge/React-18.2-61DAFB?logo=react)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104-009688?logo=fastapi)
![Supabase](https://img.shields.io/badge/Supabase-PostgreSQL-3ECF8E?logo=supabase)

## 🌟 Features

- **🎯 AI Email Categorization**: Automatic classification (Important, To-Do, Newsletter, Spam)
- **📋 Action Item Extraction**: Extract tasks and deadlines using Google Gemini
- **✍️ Auto-Draft Replies**: Generate contextual email responses
- **💬 Conversational Agent**: Chat with your inbox using natural language
- **🎨 Modern React UI**: Beautiful interface with TailwindCSS
- **⚡ Production Ready**: Deploy to Vercel + Railway + Supabase

## 🏗️ Architecture

```
React (Vercel) ↔ FastAPI (Railway) ↔ Supabase PostgreSQL ↔ Gemini API
```

**Tech Stack:**
- **Frontend**: React 18, Vite, TailwindCSS, React Router, React Query
- **Backend**: FastAPI, SQLAlchemy, PostgreSQL
- **Database**: Supabase (PostgreSQL)
- **AI**: Google Gemini Pro
- **Deployment**: Vercel (frontend) + Railway (backend)

---

## 🚀 Quick Start (Local Development)

### Prerequisites
- Node.js 18+
- Python 3.8+
- Supabase account (free tier)
- Google Gemini API key (free tier)

### 1. Clone Repository
```bash
cd email-productivity-agent
```

### 2. Backend Setup
```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add:
# - GEMINI_API_KEY
# - DATABASE_URL (Supabase connection string)

# Initialize database
python -m app.db.seed_mock_inbox

# Start backend
uvicorn app.main:app --reload
```

Backend runs at `http://localhost:8000`

### 3. Frontend Setup
```bash
cd react-frontend

# Install dependencies
npm install

# Configure environment
cp .env.example .env
# Edit .env: VITE_API_URL=http://localhost:8000

# Start frontend
npm run dev
```

Frontend runs at `http://localhost:5173`

---

## 📦 Project Structure

```
email-productivity-agent/
│
├── backend/                    # FastAPI Backend
│   ├── app/
│   │   ├── main.py            # Entry point
│   │   ├── api/               # API routes
│   │   │   ├── inbox_routes.py
│   │   │   ├── prompt_routes.py
│   │   │   ├── agent_routes.py
│   │   │   └── drafts_routes.py
│   │   ├── services/          # Business logic
│   │   │   ├── llm_service.py
│   │   │   ├── email_service.py
│   │   │   ├── prompt_service.py
│   │   │   └── agent_service.py
│   │   ├── models/            # Database models
│   │   └── db/                # Database config
│   ├── requirements.txt
│   ├── Procfile              # Railway config
│   └── .env.example
│
├── react-frontend/            # React Frontend
│   ├── src/
│   │   ├── components/       # UI components
│   │   ├── pages/            # Page components
│   │   │   ├── Inbox.jsx
│   │   │   ├── EmailDetail.jsx
│   │   │   ├── PromptConfig.jsx
│   │   │   ├── AgentChat.jsx
│   │   │   └── Drafts.jsx
│   │   ├── services/
│   │   │   └── api.js        # API client
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── vercel.json           # Vercel config
│   └── .env.example
│
├── prompts/                   # Default prompts
├── mock_inbox/               # Sample data
├── DEPLOYMENT.md             # Deployment guide
└── README.md
```

---

## 📖 Usage

### Inbox View
- View all emails with AI categorization
- Filter by category
- Batch process with "Process All"
- Real-time statistics dashboard

### Email Detail
- View full email content
- See extracted action items
- Process individual emails
- Generate reply drafts

### Prompt Configuration
- Edit categorization rules
- Customize action item extraction
- Modify auto-reply templates
- Changes apply immediately

### Agent Chat
- Ask questions about your inbox
- Get email summaries
- Find urgent/important emails
- Natural language queries

### Draft Manager
- View all generated drafts
- Link to original emails
- Edit and delete drafts
- Safe mode (no sending)

---

## 🌐 Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for complete deployment guide.

**Quick Deploy:**

1. **Supabase**: Create project, get connection string
2. **Railway**: Deploy backend with environment variables
3. **Vercel**: Deploy frontend with API URL

**Environment Variables:**

Backend (Railway):
```bash
GEMINI_API_KEY=your_key
DATABASE_URL=your_supabase_url
FRONTEND_URL=https://your-app.vercel.app
ENVIRONMENT=production
```

Frontend (Vercel):
```bash
VITE_API_URL=https://your-backend.railway.app
```

---

## 🔑 API Documentation

Interactive API docs available at `/docs` when backend is running.

### Key Endpoints

**Emails:**
- `GET /api/inbox/` - List emails
- `POST /api/inbox/process/{id}` - Process email
- `POST /api/inbox/process-all` - Batch process

**Prompts:**
- `GET /api/prompts/` - List prompts
- `PUT /api/prompts/{type}` - Update prompt

**Agent:**
- `POST /api/agent/chat` - Chat with agent

**Drafts:**
- `GET /api/drafts/` - List drafts
- `POST /api/drafts/` - Create draft
- `DELETE /api/drafts/{id}` - Delete draft

---

## 🎨 Customization

### Modify Categories

Edit `prompts/categorization_prompt.txt` or use UI:

```
Categorize emails into: Important, Newsletter, Spam, To-Do, Personal.
Personal emails are from known contacts about non-work topics.
Respond in JSON: { "category": "<value>" }
```

### Add New Features

1. Backend: Add route in `backend/app/api/`
2. Frontend: Add component in `react-frontend/src/pages/`
3. Update API service in `react-frontend/src/services/api.js`

---

## 🐛 Troubleshooting

### Backend won't start
- Check `DATABASE_URL` is correct Supabase connection string
- Verify PostgreSQL password doesn't need URL encoding
- Ensure `psycopg2-binary` is installed

### Frontend can't connect
- Verify `VITE_API_URL` matches backend URL
- Check CORS settings in `backend/app/main.py`
- Ensure backend is running

### LLM not working
- Verify `GEMINI_API_KEY` in backend `.env`
- Check API key at https://ai.google.dev/
- Review backend logs for errors

---

## 📊 Tech Details

### Backend

- **FastAPI**: Modern async Python framework
- **SQLAlchemy**: ORM with PostgreSQL
- **Pydantic**: Data validation
- **Google Generative AI**: Gemini Pro integration

### Frontend

- **React 18**: Component-based UI
- **Vite**: Lightning-fast build tool
- **TailwindCSS**: Utility-first styling
- **React Query**: Server state management
- **React Router**: Client-side routing
- **Axios**: HTTP client

### Database Schema

- **emails**: id, sender, subject, body, category, action_items, timestamp
- **prompts**: id, prompt_type, prompt_text, updated_at
- **drafts**: id, email_id, subject, body, created_at, metadata

---

## 🔐 Security

- ✅ Environment variables for secrets
- ✅ CORS restricted in production
- ✅ No email sending (draft-only mode)
- ✅ PostgreSQL connection pooling
- ✅ Input validation with Pydantic

---

## 📝 License

MIT License - Free to use and modify

---

## 🤝 Support

Need help? Check:
1. [DEPLOYMENT.md](DEPLOYMENT.md) for deployment issues
2. Backend logs in Railway dashboard
3. Frontend console in browser DevTools
4. API docs at `/docs` endpoint

---

## ✨ Credits

Built with:
- [React](https://react.dev/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [TailwindCSS](https://tailwindcss.com/)
- [Supabase](https://supabase.com/)
- [Google Gemini](https://ai.google.dev/)
- [Vercel](https://vercel.com/)
- [Railway](https://railway.app/)

---

**Made with ❤️ for productive email management**
