# 🚀 Deploy Django LMS on Render (FREE) - Step by Step

## ✅ Complete Deployment Guide

This guide will take you from local development to a live Django app on **Render** in 15 minutes.

---

## 📋 Prerequisites

Before starting, make sure you have:
- [x] This Django LMS project (✓ Already created)
- [x] Git installed on your computer
- [x] GitHub account (free)
- [x] Render account (free at render.com)

---

## ✅ STEP 1: Prepare Project Locally

### 1.1 Install Production Dependencies ✓
```bash
pip install gunicorn whitenoise
```

**Status**: ✅ Already done!

### 1.2 Update requirements.txt ✓
```bash
pip freeze > requirements.txt
```

**Status**: ✅ Already done!

---

## ✅ STEP 2: Update Django Settings

### 2.1 WhiteNoise Middleware ✓
Added to `lms_project/settings.py`:
```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # ✓ Added
    'django.contrib.sessions.middleware.SessionMiddleware',
    ...
]
```

**Status**: ✅ Already done!

### 2.2 Static Files Configuration ✓
Added to `lms_project/settings.py`:
```python
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
```

**Status**: ✅ Already done!

### 2.3 Environment Variables ✓
Added to `lms_project/settings.py`:
```python
from decouple import config, Csv

SECRET_KEY = config('SECRET_KEY', default='...')
DEBUG = config('DEBUG', default=True, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='localhost,127.0.0.1', cast=Csv())
```

**Status**: ✅ Already done!

---

## ✅ STEP 3: Create render.yaml

**Status**: ✅ Already created!

File: `render.yaml` in project root

Contains:
- Build command
- Start command with Gunicorn
- Static files configuration
- Python version
- Region (Singapore)

---

## ✅ STEP 4: Initialize Git Repository

```bash
cd c:\Users\User\Desktop\LMS\lms

# Initialize git
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit - Django LMS"
```

### View your changes:
```bash
git status
```

---

## ✅ STEP 5: Push to GitHub

### 5.1 Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `django-lms` (or any name)
3. Description: `Django Learning Management System`
4. Choose: Public (for free Render deployment)
5. Click "Create repository"

### 5.2 Add Remote and Push

```bash
# Add GitHub remote (replace USERNAME and REPO)
git remote add origin https://github.com/USERNAME/django-lms.git

# Rename branch to main if needed
git branch -M main

# Push to GitHub
git push -u origin main
```

### Example:
```bash
git remote add origin https://github.com/john123/django-lms.git
git branch -M main
git push -u origin main
```

---

## ✅ STEP 6: Deploy on Render

### 6.1 Create Render Account

1. Go to https://render.com
2. Sign up (use GitHub for easier login)
3. Verify email

### 6.2 Create New Web Service

1. Dashboard → "New +" → "Web Service"
2. Click "Connect GitHub"
3. Authorize Render to access GitHub
4. Find and select your `django-lms` repository
5. Click "Connect"

### 6.3 Configure Deployment

Fill in the form:

| Setting | Value |
|---------|-------|
| **Name** | lms-django-app |
| **Environment** | Python 3 |
| **Region** | Singapore (free tier) |
| **Branch** | main |
| **Build Command** | `pip install -r requirements.txt && python manage.py migrate && python manage.py collectstatic --noinput` |
| **Start Command** | `gunicorn lms_project.wsgi:application` |
| **Plan** | Free |

### 6.4 Add Environment Variables

Before clicking "Deploy", click "Advanced" → "Add Environment Variable"

Add these one by one:

```
Key: SECRET_KEY
Value: [Generate a new secret key - see below]

Key: DEBUG
Value: False

Key: ALLOWED_HOSTS
Value: your-app-name.onrender.com,localhost
```

### Generate a New SECRET_KEY

Run this in Python:
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

Or use this online tool: https://djecrety.ir/

### 6.5 Deploy

1. Review all settings
2. Click "Create Web Service"
3. Wait for build (2-3 minutes)
4. See your live URL!

---

## 🎯 STEP 7: Post-Deployment Tasks

### 7.1 Collect Static Files (if needed)

On Render Dashboard:
1. Click your service name
2. Click "Shell" tab
3. Run:
```bash
python manage.py collectstatic --noinput
```

### 7.2 Create Superuser on Render

In Shell:
```bash
python manage.py createsuperuser
```

Then access admin at: `https://your-app-name.onrender.com/admin/`

### 7.3 Verify Your Deployment

Visit:
- **Homepage**: `https://your-app-name.onrender.com/`
- **Courses**: `https://your-app-name.onrender.com/courses/`
- **Admin**: `https://your-app-name.onrender.com/admin/`

---

## 🚀 YOUR LIVE LINKS

Once deployed, Render gives you URLs like:

```
https://lms-django-app.onrender.com/

Your Site is Live! 🎉
```

### Share these with students:
- **Main Site**: https://lms-django-app.onrender.com/
- **Sign Up**: https://lms-django-app.onrender.com/signup/
- **Admin**: https://lms-django-app.onrender.com/admin/

---

## 📊 Deployment Architecture

```
Your Computer
    ↓
    ↓ (git push)
    ↓
GitHub Repository
    ↓
    ↓ (Render monitors)
    ↓
Render.com Build
    ├─ pip install requirements
    ├─ Django migrations
    └─ Collect static files
         ↓
Render.com Production
    ├─ Gunicorn Server
    ├─ SQLite Database
    └─ WhiteNoise Static Files
         ↓
Live URL (Public)
```

---

## ⚠️ Important Notes

### Free Tier Limitations
- ✅ Free for small projects
- ✅ 0.5 CPU / 512MB RAM
- ⚠️ Spins down after 15 min inactivity
- ⚠️ Data resets on redeploy (SQLite limitation)

### For Production Use
- Upgrade to paid plan
- Use PostgreSQL (not SQLite)
- Add custom domain
- Enable auto-deploy
- Setup monitoring

---

## 🔧 Troubleshooting

### Build Failed?
Check the build logs in Render dashboard:
1. Click your service
2. Scroll down to see error messages
3. Common issues:
   - Missing dependencies in requirements.txt
   - Wrong startCommand (typo in project name)
   - Environment variables not set

### App Won't Start?
1. Check logs: Click service → "Logs" tab
2. Verify SECRET_KEY is set
3. Check ALLOWED_HOSTS includes your domain
4. Ensure DEBUG=False in production

### Static Files Not Loading?
1. Run collectstatic on Render Shell
2. Verify WhiteNoise middleware added
3. Check STATICFILES_STORAGE setting

### Database Issues?
1. Current: SQLite (limited)
2. For production: Add PostgreSQL
3. Data resets on redeploy with SQLite

---

## 📈 Next Steps (Optional)

### Add Monitoring
- Render → Notifications → Add Slack/Email

### Upgrade to Paid
- More resources
- PostgreSQL database
- Always-on instance
- Custom domain

### Setup Custom Domain
1. Render → Settings → Custom Domains
2. Add your domain (example.com)
3. Update DNS records
4. Wait for verification

### Enable Auto-Deploy
- Already enabled by default
- Automatically deploys on every git push
- Disable in Settings if needed

---

## ✅ Deployment Checklist

Before deploying:
- [ ] requirements.txt updated
- [ ] WhiteNoise middleware added
- [ ] Static files configuration set
- [ ] Environment variables prepared
- [ ] render.yaml created
- [ ] Git initialized
- [ ] Code pushed to GitHub
- [ ] GitHub repo is PUBLIC

After deploying:
- [ ] Visit homepage
- [ ] Test signup/login
- [ ] Test course browsing
- [ ] Test enrollment
- [ ] Access admin panel
- [ ] Create superuser on Render
- [ ] Verify static files load

---

## 🎓 Your LMS is Now LIVE! 🎉

### You now have:
✅ Django app running on Render  
✅ Free hosting with render.com  
✅ Custom URL (lms-django-app.onrender.com)  
✅ Students can access worldwide  
✅ Professional deployment setup  

### Students can now:
1. Visit your live URL
2. Sign up for accounts
3. Browse engineering courses
4. Enroll in courses
5. Track enrollment status

---

## 📞 Support

### If you get stuck:

**Render Documentation**: https://render.com/docs

**Django Deployment**: https://docs.djangoproject.com/en/5.2/howto/deployment/

**GitHub Help**: https://help.github.com/

**Stack Overflow**: Tag with `[django]` and `[render]`

---

## 🚀 DEPLOYMENT COMPLETE!

Your Django LMS is now **LIVE and ACCESSIBLE** worldwide!

**Share your live URL with students:** 

```
https://your-app-name.onrender.com/
```

**Happy Teaching! 📚**
