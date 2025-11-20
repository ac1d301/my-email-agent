# 🧪 Local Testing Guide

## ✅ Prerequisites Checklist

- [x] Node.js 18+ installed
- [x] Python 3.11 installed
- [x] Supabase account created
- [ ] Gemini API key obtained

---

## 📋 Step-by-Step Testing Instructions

### **1️⃣ Backend Setup**

#### A. Install Dependencies ✅ (Already Done)
```bash
cd backend
pip install -r requirements.txt
```

#### B. Configure Environment Variables

Edit `backend/.env` and ensure these are set:

```env
# Google Gemini API Key (REQUIRED for LLM features)
GEMINI_API_KEY=your_actual_gemini_api_key_here

# Supabase PostgreSQL Database URL ✅ (Already configured)
DATABASE_URL=postgresql://postgres:12321@db.melozmperaaizcmjwgvj.supabase.co:5432/postgres

# Frontend URL (for CORS)
FRONTEND_URL=http://localhost:5173

# Environment
ENVIRONMENT=development
```

**🔑 Get Your Gemini API Key:**
1. Go to: https://ai.google.dev/
2. Click "Get API Key"
3. Create a new key
4. Copy and paste into `.env`

#### C. Seed Database ✅ (Already Done)
```bash
python -m app.db.seed_mock_inbox
```

#### D. Start Backend Server
```bash
python -m uvicorn app.main:app --reload
```

**✅ Backend running at: http://localhost:8000**

**📚 API Documentation: http://localhost:8000/docs**

---

### **2️⃣ Frontend Setup**

#### A. Install Dependencies
```bash
cd ../frontend
npm install
```

#### B. Configure Environment Variables

The frontend `.env` should already exist. Verify it contains:

```env
VITE_API_URL=http://localhost:8000
```

#### C. Start Frontend Server
```bash
npm run dev
```

**✅ Frontend running at: http://localhost:5173**

---

## 🎯 Testing the Features

### **1. Inbox View** 
- Open: http://localhost:5173/
- You should see 20 mock emails
- Categories: Important, To-Do, Newsletter, Spam
- Filter by category using the tabs

### **2. Process Emails**
- Click on any email to view details
- Click "Process Email" button
  - Categorizes the email
  - Extracts action items
  - *Requires Gemini API key*

### **3. Batch Processing**
- On inbox page, click "Process All"
- Processes all unprocessed emails
- *Requires Gemini API key*

### **4. Generate Reply Drafts**
- Open an email detail page
- Click "Generate Reply Draft"
- Drafts saved to database
- *Requires Gemini API key*

### **5. Agent Chat**
- Navigate to: http://localhost:5173/agent
- Ask questions like:
  - "What are my important emails?"
  - "Summarize my to-do list"
  - "Show me urgent emails"
- *Requires Gemini API key*

### **6. Drafts Manager**
- Navigate to: http://localhost:5173/drafts
- View all generated drafts
- Edit or delete drafts

### **7. Prompt Configuration**
- Navigate to: http://localhost:5173/prompts
- Edit categorization rules
- Modify action item extraction
- Customize reply templates
- Changes apply immediately

---

## 🔍 Quick Health Checks

### Backend Health Check
```bash
curl http://localhost:8000/health
# or visit in browser
```

### Database Connection
```bash
cd backend
python test_db_connection.py
```

### Frontend Build Test
```bash
cd frontend
npm run build
```

---

## ⚠️ Troubleshooting

### Backend Issues

**Problem: "No module named 'sqlalchemy'"**
```bash
cd backend
pip install -r requirements.txt
```

**Problem: "DATABASE_URL not set"**
- Check `backend/.env` file exists
- Verify DATABASE_URL format: `postgresql://postgres:PASSWORD@HOST:5432/postgres`

**Problem: "⚠️ No valid Gemini API key"**
- LLM features will be disabled
- Get API key from https://ai.google.dev/
- Add to `backend/.env` as `GEMINI_API_KEY=...`

### Frontend Issues

**Problem: "Cannot connect to backend"**
- Ensure backend is running on port 8000
- Check `frontend/.env` has `VITE_API_URL=http://localhost:8000`
- Verify CORS settings in `backend/app/main.py`

**Problem: "npm install fails"**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### CORS Errors
- Backend already configured for `http://localhost:5173`
- If using different port, update `backend/.env` FRONTEND_URL

---

## 📊 Expected Behavior

### With Gemini API Key ✅
- ✅ Email categorization works
- ✅ Action item extraction works
- ✅ Reply draft generation works
- ✅ Agent chat works

### Without Gemini API Key ⚠️
- ✅ View emails (from database)
- ✅ Filter by category (if already processed)
- ✅ View drafts
- ✅ Edit prompts
- ❌ Process emails (LLM disabled)
- ❌ Generate drafts (LLM disabled)
- ❌ Agent chat (LLM disabled)

---

## 🧪 Testing Checklist

- [ ] Backend starts without errors
- [ ] Frontend starts without errors
- [ ] Can view inbox with 20 mock emails
- [ ] Can filter emails by category
- [ ] Can view email details
- [ ] Can process individual email (with API key)
- [ ] Can batch process all emails (with API key)
- [ ] Can generate reply draft (with API key)
- [ ] Can chat with agent (with API key)
- [ ] Can view and manage drafts
- [ ] Can edit prompt configurations

---

## 🎉 Success Criteria

**Backend:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     💬 Gemini LLM Initialized Successfully
```

**Frontend:**
```
VITE v5.x.x  ready in xxx ms
➜  Local:   http://localhost:5173/
➜  Network: use --host to expose
```

**Browser:**
- Navigate to http://localhost:5173
- See beautiful email inbox interface
- No console errors
- Can interact with UI

---

## 📝 Quick Commands Summary

```bash
# Terminal 1: Backend
cd backend
python -m uvicorn app.main:app --reload

# Terminal 2: Frontend
cd frontend
npm run dev

# Terminal 3: Testing
curl http://localhost:8000/health
curl http://localhost:8000/api/inbox/
```

---

## 🔗 Useful URLs

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Docs (Swagger)**: http://localhost:8000/docs
- **API Docs (ReDoc)**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

---

## 🚀 Next Steps

After local testing:
1. Get Gemini API key for full functionality
2. Test all features end-to-end
3. Review deployment guide: [DEPLOYMENT.md](DEPLOYMENT.md)
4. Deploy to production (Vercel + Railway + Supabase)

---

**Happy Testing! 🎉**
