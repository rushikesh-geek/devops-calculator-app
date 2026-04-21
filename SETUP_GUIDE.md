# DevOps CI/CD Project Setup Guide

Complete step-by-step instructions to get your DevOps calculator app running with automated CI/CD deployment to Render.

---

## 📋 Project Overview

This project includes:
- **Flask Calculator App** with 4 math operations (add, subtract, multiply, divide)
- **REST API endpoints** that accept query parameters
- **Automated Tests** using pytest with edge case coverage (divide by zero)
- **GitHub Actions CI/CD Pipeline** that runs tests and deploys automatically
- **Render Deployment** for live hosting

### CI/CD Flow
```
Developer Push → GitHub Actions → Tests Run → Deploy to Render (Live!)
```

---

## 🎯 Phase 1: Set Up Render Account (Free)

### Step 1.1: Create Render Account

1. Go to [render.com](https://render.com)
2. Click **"Get Started"** or **"Sign Up"**
3. Choose **"Sign up with GitHub"** (easiest option)
4. Authorize Render to access your GitHub account
5. Complete profile setup

### Step 1.2: Create a New Web Service on Render

1. On Render dashboard, click **"+ New +"** → **"Web Service"**
2. Select **"Build and deploy from a GitHub repository"**
3. Click **"Connect account"** if needed (authorize Render with GitHub)
4. Search for your repository name in the list
5. Click **"Connect"** next to your repo

### Step 1.3: Configure the Web Service

Fill in these settings:

| Field | Value |
|-------|-------|
| **Name** | `devops-calculator-app` (or your choice) |
| **Branch** | `main` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `gunicorn app:app` |
| **Environment** | Python 3 |
| **Plan** | Free |

6. Click **"Create Web Service"**
7. **Wait 2-3 minutes** for the first deployment (it will fail because we haven't set secrets yet—that's OK)

### Step 1.4: Find Your Render Service ID

1. On the Web Service page, look at the **URL** at the top:
   - Format: `https://devops-calculator-app-xxxxx.onrender.com`
   - The part after the dash and before `.onrender.com` is your **Service ID** (e.g., `xxxxx`)
   
2. You can also find it in the service name—the random ID suffix is part of it.

3. **Copy this ID** (you'll need it for GitHub Secrets)

### Step 1.5: Generate Render API Key

1. Click your **Profile icon** (top right) → **"Account Settings"**
2. Scroll down to **"API Keys"**
3. Click **"Create API Key"**
4. Give it a name: `GitHub Actions Deploy`
5. Copy the key immediately and save it (you won't see it again!)
6. **Keep this safe**—it's sensitive!

---

## 🔐 Phase 2: Add GitHub Secrets

GitHub Secrets store sensitive data (API keys) securely. The CI/CD pipeline reads these secrets to deploy without exposing them in code.

### Step 2.1: Add RENDER_API_KEY Secret

1. Go to your GitHub repository
2. Click **Settings** (top menu)
3. In left sidebar, click **Secrets and variables** → **Actions**
4. Click **"New repository secret"**
5. **Name:** `RENDER_API_KEY`
6. **Value:** Paste the Render API Key you copied above
7. Click **"Add secret"**

### Step 2.2: Add RENDER_SERVICE_ID Secret

1. Click **"New repository secret"** again
2. **Name:** `RENDER_SERVICE_ID`
3. **Value:** Your Service ID (the random part of your Render URL)
4. Click **"Add secret"**

**Verify:** You should see both secrets listed under "Repository secrets"

---

## 🚀 Phase 3: Git Setup & Push Code

Your project folder is: `d:\devops_pipeline\devops-python-app`

### Step 3.1: Initialize Git Repository

Open PowerShell and navigate to your project:

```powershell
cd d:\devops_pipeline\devops-python-app
```

Initialize Git:

```powershell
git init
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

### Step 3.2: Create Local Commits

```powershell
git add .
git commit -m "Initial commit: DevOps calculator app with CI/CD"
```

### Step 3.3: Add Remote Repository

On GitHub, create a **new repository**:

1. Go to [github.com/new](https://github.com/new)
2. **Repository name:** `devops-calculator-app` (or your choice)
3. **Description:** "Flask calculator app with CI/CD pipeline"
4. Choose **Public** (free GitHub repos must be public for Actions to work on free tier)
5. **Do NOT** initialize with README (you have files already)
6. Click **"Create repository"**

Now link your local repo to GitHub:

```powershell
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/devops-calculator-app.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username.

---

## ✅ Phase 4: Trigger & Verify CI/CD Pipeline

### Step 4.1: Watch GitHub Actions

1. Go to your GitHub repository
2. Click **"Actions"** tab (top menu)
3. You should see your workflow running (look for a yellow dot next to your commit)

### Step 4.2: Wait for Pipeline to Complete

The pipeline runs in this order:
1. ✅ **Checkout** - Pulls your code
2. ✅ **Setup Python 3.11** - Installs Python
3. ✅ **Install dependencies** - Runs `pip install -r requirements.txt`
4. ✅ **Run tests** - Executes pytest (all tests should PASS)
5. ✅ **Verify app starts** - Confirms Flask app launches
6. ✅ **Deploy to Render** - Calls Render API to trigger deployment

**Expected output:** Green checkmarks for all steps (except deploy might show as warning—that's OK)

### Step 4.3: Check Test Results

Click on the **workflow run** to see details:

```
✓ Run tests with pytest
   test_app.py::TestCalculatorFunctions::test_add PASSED
   test_app.py::TestCalculatorFunctions::test_subtract PASSED
   test_app.py::TestCalculatorFunctions::test_multiply PASSED
   test_app.py::TestCalculatorFunctions::test_divide PASSED
   test_app.py::TestCalculatorFunctions::test_divide_by_zero PASSED
   ...
```

All tests should show **PASSED** (14 total)

---

## 🌐 Phase 5: Verify Live Deployment on Render

### Step 5.1: Check Render Dashboard

1. Go to [render.com/dashboard](https://render.com/dashboard)
2. Click on your Web Service (`devops-calculator-app`)
3. Look at the **Status** (top right):
   - 🟢 **Live** = App is running!
   - 🟡 **Deploying** = Wait a minute
   - 🔴 **Deploy failed** = Check logs (click "Events" tab)

### Step 5.2: View Your Live App

1. Click the URL at the top of the service page (looks like `https://devops-calculator-app-xxxxx.onrender.com`)
2. You should see:
```json
{
  "message": "Welcome to the DevOps Calculator API",
  "endpoints": { ... }
}
```

3. **Celebrate! 🎉 Your app is live!**

### Step 5.3: Test API Endpoints in Browser

Try these URLs in your browser (replace the domain with your actual Render URL):

**Addition:**
```
https://devops-calculator-app-xxxxx.onrender.com/add?a=10&b=5
```
Response: `{"operation": "add", "a": 10, "b": 5, "result": 15}`

**Subtraction:**
```
https://devops-calculator-app-xxxxx.onrender.com/subtract?a=10&b=3
```
Response: `{"operation": "subtract", "a": 10, "b": 3, "result": 7}`

**Multiplication:**
```
https://devops-calculator-app-xxxxx.onrender.com/multiply?a=6&b=7
```
Response: `{"operation": "multiply", "a": 6, "b": 7, "result": 42}`

**Division:**
```
https://devops-calculator-app-xxxxx.onrender.com/divide?a=20&b=4
```
Response: `{"operation": "divide", "a": 20, "b": 4, "result": 5.0}`

**Division by Zero (Error Test):**
```
https://devops-calculator-app-xxxxx.onrender.com/divide?a=5&b=0
```
Response: `{"error": "Cannot divide by zero"}`

---

## 🔄 Continuous Deployment (The Magic Part!)

From now on, **every time you push to `main`**:

1. GitHub Actions automatically runs
2. Tests are executed
3. If tests pass, deployment to Render is triggered
4. Your live app updates automatically!

### Test the CI/CD Flow

1. Edit `app.py` (change a comment or message)
2. Commit and push:
   ```powershell
   git add .
   git commit -m "Update message"
   git push
   ```
3. Go to **Actions** tab on GitHub
4. Watch the pipeline run
5. Check Render dashboard—it will redeploy in ~1 minute

---

## 📊 Project File Breakdown

### `app.py`
- **Purpose:** Flask web application with calculator logic
- **Contains:** 4 math functions + 5 REST API endpoints
- **Runs on:** Port 5000 (localhost) or 0.0.0.0 (production)

### `requirements.txt`
- **Purpose:** Lists Python packages needed
- **Packages:** 
  - `flask` - Web framework
  - `pytest` - Testing framework
  - `gunicorn` - Production web server

### `test_app.py`
- **Purpose:** Automated tests for the app
- **Contains:** 14 tests covering:
  - Calculator functions (add, subtract, multiply, divide)
  - API endpoints (JSON responses)
  - Edge cases (divide by zero, invalid input)

### `Procfile`
- **Purpose:** Tells Render how to start the app
- **Command:** `gunicorn app:app` (runs Flask with production server)

### `.github/workflows/ci-cd.yml`
- **Purpose:** GitHub Actions workflow configuration
- **Jobs:** 
  - `build-and-test` - Runs on every push/PR
  - `deploy` - Runs only on main branch after tests pass

---

## 🆘 Troubleshooting

### Pipeline Failed at "Run Tests"
**Check:** Look at pytest output in Actions log
- Red errors show which tests failed
- **Fix:** Update `test_app.py` or `app.py` to match

### Deploy Step Shows Error
**This is often not a blocker!** The API hook might fail but Render could still be deploying.
- **Check:** Go to Render dashboard and look at the "Events" tab
- **Status:** If "Live", your app is running despite the warning

### App Shows "Application Error" on Render
**Check:** Click "Logs" on Render dashboard
- Shows Python errors if app won't start
- Common issue: Missing dependencies in `requirements.txt`
- **Fix:** Update requirements.txt and push again

### Render Service Won't Deploy
1. Verify **Build Command:** `pip install -r requirements.txt`
2. Verify **Start Command:** `gunicorn app:app`
3. Check **Logs** tab for error messages
4. Verify repo is connected (check "Git Deploy" section)

### GitHub Secrets Not Working
1. Go to **Settings → Secrets and variables → Actions**
2. Verify both `RENDER_API_KEY` and `RENDER_SERVICE_ID` exist
3. Check spelling in `.github/workflows/ci-cd.yml` (must match exactly)
4. Secrets are case-sensitive!

---

## 📈 Next Steps & Enhancements

Once this is working, you can:

1. **Add more endpoints** (power, square root, etc.)
2. **Add database** (SQLite, PostgreSQL) to store calculations
3. **Add authentication** (login, user accounts)
4. **Add monitoring** (Render built-in or Sentry for errors)
5. **Add staging environment** (test branch → test.render.com)
6. **Add email notifications** when deployments fail

---

## 📚 Reference Links

- **Render Documentation:** https://render.com/docs
- **GitHub Actions:** https://github.com/features/actions
- **Flask Documentation:** https://flask.palletsprojects.com
- **Pytest Guide:** https://docs.pytest.org

---

**You've built a production-grade CI/CD pipeline! 🚀**
