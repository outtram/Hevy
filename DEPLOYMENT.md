# Deployment Guide - Hevy Workout Analyzer

This guide covers deploying your Hevy Workout Analyzer to **Vercel** and **Cloudflare**.

---

## 🚀 Option 1: Vercel (Flask App) - RECOMMENDED

Vercel supports Python/Flask natively and is the easiest deployment option.

### Setup

1. **Install Vercel CLI** (optional, or use web dashboard):
   ```bash
   npm i -g vercel
   ```

2. **Set Environment Variable**:
   ```bash
   vercel env add HEVY_API_KEY
   # Enter: 394e6674-32e8-4955-925e-19189d01d0e3
   ```

3. **Deploy**:
   ```bash
   vercel
   ```

That's it! Your Flask app will be deployed with the `vercel.json` configuration.

### Alternative: Deploy via GitHub

1. Go to [vercel.com](https://vercel.com)
2. Click "Import Project"
3. Connect your GitHub repository
4. Add environment variable:
   - Key: `HEVY_API_KEY`
   - Value: `394e6674-32e8-4955-925e-19189d01d0e3`
5. Deploy!

---

## ☁️ Option 2: Cloudflare Pages (Static HTML)

Cloudflare Pages works best with the static HTML version (`index.html`).

### Method A: Direct API Calls (Simplest)

1. **Edit `index.html`**:
   - Replace `YOUR_API_KEY_HERE` with `394e6674-32e8-4955-925e-19189d01d0e3`

2. **Deploy to Cloudflare Pages**:
   ```bash
   # Install Wrangler CLI
   npm install -g wrangler

   # Login
   wrangler login

   # Deploy
   wrangler pages publish . --project-name=hevy-analyzer
   ```

3. **Or use Cloudflare Dashboard**:
   - Go to Cloudflare Dashboard → Pages
   - Create new project
   - Connect GitHub repo
   - Build settings: None (static site)
   - Deploy!

### Method B: With Cloudflare Worker Proxy (Better Security)

If you want to keep your API key secret (not in the browser):

1. **Deploy Worker**:
   ```bash
   wrangler secret put HEVY_API_KEY
   # Enter: 394e6674-32e8-4955-925e-19189d01d0e3

   wrangler publish
   ```

2. **Update `index.html`**:
   - Change `BASE_URL` from `https://api.hevyapp.com/v1` to `/api`
   - Remove `API_KEY` constant (Worker handles it)

3. **Configure in `wrangler.toml`**:
   - Set your custom domain/route

---

## 🎯 Comparison

| Platform | Type | Pros | Cons |
|----------|------|------|------|
| **Vercel** | Flask App | ✅ Easy setup<br>✅ API key hidden<br>✅ Works immediately | ❌ Cold starts |
| **Cloudflare Pages** | Static | ✅ Very fast<br>✅ Free tier generous | ❌ API key exposed (unless using Worker) |
| **Cloudflare Workers** | Proxy | ✅ Fast<br>✅ API key hidden<br>✅ Edge computing | ❌ Slightly more complex |

---

## 📝 Files for Each Platform

### Vercel (Flask)
- `app.py` - Main Flask application
- `vercel.json` - Vercel configuration
- `requirements.txt` - Python dependencies
- `Procfile` - For backup deployment

### Cloudflare Pages
- `index.html` - Static web app
- No build process needed

### Cloudflare Workers
- `worker.js` - API proxy
- `wrangler.toml` - Worker configuration
- `index.html` - Frontend

---

## 🔐 Security Note

**For Cloudflare Pages (Method A)**: Your API key will be visible in the browser's source code. This is generally okay for personal use, but if you want better security, use Cloudflare Workers (Method B).

**For Vercel & Cloudflare Workers**: API key is stored as an environment variable/secret and never exposed to the browser.

---

## 🧪 Testing Locally

### Flask App (Vercel)
```bash
export HEVY_API_KEY="394e6674-32e8-4955-925e-19189d01d0e3"
python app.py
# Visit http://localhost:5000
```

### Static HTML (Cloudflare)
```bash
# Edit index.html to add API key
python -m http.server 8000
# Visit http://localhost:8000
```

---

## 🎉 Recommendation

**Use Vercel** if you want:
- Easiest setup
- API key security
- Don't mind Flask/Python

**Use Cloudflare Pages** if you want:
- Fastest performance
- Simplest architecture
- Don't mind API key exposure (or willing to setup Worker proxy)

Both are free for personal projects!
