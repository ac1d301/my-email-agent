# Deployment Guide - Email Productivity Agent

Complete guide for deploying Email Productivity Agent to production using Vercel (frontend) and Railway (backend).

---

## 🏗️ Architecture

```
React Frontend (Vercel) ↔ FastAPI Backend (Railway) ↔ Supabase PostgreSQL
                                    ↓
                              Gemini API
```

---

## Part 1: Supabase Setup

### 1.1 Create Supabase Project

1. Go to https://supabase.com
2. Click "Start your project"
3. Sign in with GitHub
4. Click "New Project"
5. Fill in:
   - **Name**: `email-agent-db` (or your choice)
   - **Database Password**: Generate a strong password (save it!)
   - **Region**: Choose closest to you
6. Click "Create new project" (takes 2-3 minutes)

### 1.2 Get Database Connection String

1. In Supabase Dashboard, click your project
2. Go to **Settings** → **Database**
3. Scroll to "Connection string" section  
4. Select **URI** tab
5. Copy the connection string (looks like):
   ```
   postgresql://postgres.[PROJECT-REF]:[PASSWORD]@aws-0-[REGION].pooler.supabase.com:5432/postgres
   ```
6. Replace `[PASSWORD]` with your actual database password
7. Save this connection string - you'll need it for Railway

### 1.3 Initialize Database Tables

Run the seeder script locally first to create tables:

```bash
cd backend
# Set DATABASE_URL in .env
python -m app.db.seed_mock_inbox
```

---

## Part 2: Railway Backend Deployment

### 2.1 Create Railway Account

1. Go to https://railway.app
2. Sign in with GitHub
3. Click "New Project"
4. Select "Deploy from GitHub repo"
5. Connect your GitHub account
6. Select your repository

### 2.2 Configure Railway Project

1. Select `backend` folder as root directory:
   - Click "Settings"
   - Set **Root Directory**: `backend`
   
2. Set **Start Command**:
   ```
   uvicorn app.main:app --host 0.0.0.0 --port $PORT
   ```

### 2.3 Add Environment Variables

In Railway dashboard, go to **Variables** tab and add:

```bash
# Required
GEMINI_API_KEY=your_gemini_api_key_here
DATABASE_URL=your_supabase_connection_string_here

# Deployment config
ENVIRONMENT=production
FRONTEND_URL=https://your-app.vercel.app

# Railway auto-sets this
# PORT=8000
```

**Get your Gemini API Key:**
1. Go to https://ai.google.dev/
2. Click "Get API key in Google AI Studio"
3. Create API key
4. Copy and paste into Railway

### 2.4 Deploy

1. Railway will auto-deploy on push
2. Wait for build to complete (2-3 minutes)
3. Copy your Railway URL (looks like `https://your-app.up.railway.app`)
4. Test it: `https://your-app.up.railway.app/docs`

---

## Part 3: Vercel Frontend Deployment

### 3.1 Create Vercel Account

1. Go to https://vercel.com
2. Sign in with GitHub
3. Click "Add New..." → "Project"
4. Import your GitHub repository

### 3.2 Configure Vercel Project

1. **Framework Preset**: Vite
2. **Root Directory**: `react-frontend`
3. **Build Command**: `npm run build`
4. **Output Directory**: `dist`
5. **Install Command**: `npm install`

### 3.3 Add Environment Variables

In Vercel dashboard, go to **Settings** → **Environment Variables**:

```bash
VITE_API_URL=https://your-backend.up.railway.app
```

Replace with your actual Railway URL from Part 2.

### 3.4 Deploy

1. Click "Deploy"
2. Wait for build (1-2 minutes)
3. Visit your Vercel URL (looks like `https://your-app.vercel.app`)

---

## Part 4: Post-Deployment

### 4.1 Update Backend CORS

Go back to Railway environment variables and update:

```bash
FRONTEND_URL=https://your-actual-app.vercel.app
```

Replace with your actual Vercel URL.

### 4.2 Test End-to-End

1. Visit your Vercel URL
2. Check backend status in header (should show "Backend Online")
3. Try to load inbox
4. Process an email
5. Use agent chat
6. Edit a prompt

### 4.3 Load Sample Data

SSH into Railway or run locally:

```bash
# Set DATABASE_URL to Supabase
python -m app.db.seed_mock_inbox
```

---

## 🔧Troubleshooting

### Frontend shows "Backend Offline"

1. Check Railway deployment status
2. Verify `VITE_API_URL` in Vercel matches Railway URL
3. Check Railway logs for errors
4. Verify CORS settings in `main.py`

### "Database connection failed"

1. Verify Supabase connection string is correct
2. Check password doesn't contain special characters that need escaping
3. Ensure Supabase project is active
4. Check Railway logs for specific error

### LLM features not working

1. Verify `GEMINI_API_KEY` in Railway
2. Check API key is valid at https://ai.google.dev/
3. Review Railway logs for API errors

### CORS errors in browser console

1. Ensure `FRONTEND_URL` in Railway matches Vercel URL exactly
2. Don't include trailing slash
3. Check `ENVIRONMENT=production` in Railway
4. Redeploy after updating environment variables

---

## 📊 Monitoring

### Railway Logs
```bash
# View in Railway dashboard
Settings → Deployments → Click deployment → View logs
```

### Vercel Logs
```bash
# View in Vercel dashboard
Deployments → Click deployment → Build Logs / Function Logs
```

### Supabase Logs
```bash
# View in Supabase dashboard
Dashboard → Logs → Postgres Logs
```

---

## 🔄 Continuous Deployment

Both Vercel and Railway auto-deploy on git push:

```bash
git add .
git commit -m "Update feature"
git push origin main
```

**Deployment triggers:**
- Vercel: Any push to `react-frontend/`
- Railway: Any push to `backend/`

---

## 💰 Cost Estimates

All services have generous free tiers:

- **Supabase**: Free tier includes 500MB database, 2GB bandwidth
- **Railway**: $5/month credit, then $0.000463 per GB-hour
- **Vercel**: 100GB bandwidth/month
- **Gemini API**: Free tier with rate limits

**Estimated monthly cost**: $0-$10 for development/demo usage

---

## 🚀 Production Checklist

- [ ] Custom domain configured (optional)
- [ ] Environment variables set correctly
- [ ] Database backed up
- [ ] API rate limiting configured
- [ ] Error monitoring set up (Sentry, etc.)
- [ ] Analytics configured (optional)
- [ ] SSL certificates valid
- [ ] CORS restricted to actual domain
- [ ] Secrets rotated (API keys, DB password)

---

## 🔐 Security Best Practices

1. **Never commit `.env` files**
2. **Rotate API keys regularly**
3. **Use strong database passwords**
4. **Restrict CORS to specific origins**
5. **Enable Supabase Row Level Security (RLS)**
6. **Monitor API usage for anomalies**
7. **Keep dependencies updated**

---

## 📚 Additional Resources

- [Vercel Documentation](https://vercel.com/docs)
- [Railway Documentation](https://docs.railway.app/)
- [Supabase Documentation](https://supabase.com/docs)
- [FastAPI Deployment](https://fastapi.tiangolo.com/deployment/)
- [Vite Deployment](https://vitejs.dev/guide/static-deploy.html)

---

**Deployment complete! 🎉**

Your Email Productivity Agent is now live and accessible worldwide!
