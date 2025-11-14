# 🔧 PRODUCTION CONFIGURATION GUIDE

## Environment Variables for Render Deployment

This guide explains all the environment variables you need to set on Render.

---

## 📝 REQUIRED ENVIRONMENT VARIABLES

### 1. SECRET_KEY (REQUIRED)

**What it is**: Django's secret encryption key

**How to generate**:

Option A - Using Python:
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

Option B - Online Tool:
https://djecrety.ir/

**Example value**:
```
o8%9f^h2&x@#$%$s1!2@3$%q9&p8*l7k6j5h4g3f2e1d0c9b8a
```

**Where to set on Render**:
```
Key:   SECRET_KEY
Value: [Your generated secret key]
Sync:  ☐ Uncheck "Sync"
```

---

### 2. DEBUG (REQUIRED)

**What it is**: Django debug mode

**For Render (Production)**:
```
Key:   DEBUG
Value: False
```

**⚠️ IMPORTANT**: Always set to `False` in production!

---

### 3. ALLOWED_HOSTS (REQUIRED)

**What it is**: Which domains can access your app

**For Render**:
```
Key:   ALLOWED_HOSTS
Value: lms-django-app.onrender.com,localhost
```

**Replace `lms-django-app` with your actual Render app name!**

---

## 🗄️ OPTIONAL: DATABASE VARIABLES

### For PostgreSQL (Paid Plan)

If you upgrade to paid Render plan with PostgreSQL:

```
DATABASE_URL = [Render will provide this]
```

Your settings.py already supports this via decouple.

---

## 📋 COMPLETE ENVIRONMENT VARIABLE SETUP

### Quick Copy-Paste (Update values first!)

```
SECRET_KEY=YOUR_GENERATED_SECRET_KEY_HERE
DEBUG=False
ALLOWED_HOSTS=lms-django-app.onrender.com,localhost
```

---

## ✅ HOW TO SET ON RENDER

### Step 1: Go to Your Service
1. Render Dashboard
2. Click your service name (lms-django-app)

### Step 2: Go to Settings
1. Click "Environment" tab

### Step 3: Add Variables
For each variable:
1. Click "Add Environment Variable"
2. Fill in Key
3. Fill in Value
4. Click "Save"

### Result
Should look like:
```
SECRET_KEY  |  o8%9f^h2&x@#$%$s1!2@...
DEBUG       |  False
ALLOWED_HOSTS | lms-django-app.onrender.com,localhost
```

---

## 🔒 SECURITY BEST PRACTICES

### For Django LMS Production

✅ DO:
- [x] Use strong SECRET_KEY
- [x] Set DEBUG = False
- [x] List specific ALLOWED_HOSTS
- [x] Use HTTPS (Render provides free SSL)
- [x] Keep environment variables secret
- [x] Never commit .env file to Git

❌ DON'T:
- [ ] Use weak or simple SECRET_KEY
- [ ] Set DEBUG = True in production
- [ ] Use ALLOWED_HOSTS = ['*']
- [ ] Share SECRET_KEY in Git
- [ ] Commit environment variables

---

## 📚 CONFIGURATION EXPLAINED

### How settings.py Uses These Variables

```python
# From lms_project/settings.py

# Uses environment variable or default
SECRET_KEY = config('SECRET_KEY', default='...')

# Checks if DEBUG env var is set
DEBUG = config('DEBUG', default=True, cast=bool)

# Splits comma-separated hosts
ALLOWED_HOSTS = config('ALLOWED_HOSTS', 
                       default='localhost,127.0.0.1', 
                       cast=Csv())
```

---

## 🌍 DOMAIN CONFIGURATION

### If You Have Your Own Domain

Later, update ALLOWED_HOSTS:

```
ALLOWED_HOSTS = mydomain.com,www.mydomain.com,lms-django-app.onrender.com
```

Then point your domain to Render:
1. Render → Settings → Custom Domains
2. Add your domain
3. Update DNS records
4. Wait for verification

---

## 📊 ENVIRONMENT VARIABLE CHECKLIST

### Before Deploying
- [ ] Generated SECRET_KEY
- [ ] Copied SECRET_KEY value
- [ ] Set DEBUG = False
- [ ] Found your Render app name
- [ ] Know your Render domain

### During Render Setup
- [ ] Added SECRET_KEY variable
- [ ] Added DEBUG variable
- [ ] Added ALLOWED_HOSTS variable
- [ ] Saved all variables

### After Deployment
- [ ] App loads without errors
- [ ] Static files load
- [ ] Admin panel works
- [ ] Database migrations complete

---

## 🆘 COMMON ISSUES

### Issue: "Secret key not set"
**Solution**: 
1. Generate new SECRET_KEY
2. Add to Render environment variables
3. Redeploy

### Issue: "Allowed host mismatch"
**Solution**:
1. Check your actual Render URL
2. Update ALLOWED_HOSTS variable
3. Redeploy

### Issue: "DEBUG mode error on Render"
**Solution**:
1. Make sure DEBUG = False
2. Check Render logs for actual errors
3. Restart service

### Issue: "Static files not loading"
**Solution**:
1. Not a variable issue
2. Run: `python manage.py collectstatic --noinput`
3. Check WhiteNoise is installed

---

## 📝 NOTES FOR YOUR LMS

### Your LMS uses:
- SQLite (free, resets on redeploy)
- WhiteNoise (static files)
- Gunicorn (production server)
- Django (web framework)

### Environment-specific settings:
- **Development** (localhost):
  - DEBUG = True
  - ALLOWED_HOSTS = ['localhost', '127.0.0.1']
  
- **Production** (Render):
  - DEBUG = False
  - ALLOWED_HOSTS = ['your-app.onrender.com']

---

## 🚀 FOR ADVANCED USERS

### Upgrade to Production Setup

```python
# Add to settings.py for production

# Security headers
SECURE_SSL_REDIRECT = config('SECURE_SSL_REDIRECT', default=True, cast=bool)
SESSION_COOKIE_SECURE = config('SESSION_COOKIE_SECURE', default=True, cast=bool)
CSRF_COOKIE_SECURE = config('CSRF_COOKIE_SECURE', default=True, cast=bool)

# HSTS (HTTP Strict Transport Security)
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
```

---

## ✨ FINAL CHECKLIST

```
RENDER DEPLOYMENT CONFIGURATION
═══════════════════════════════════

Before Deployment:
☐ Generated SECRET_KEY from djecrety.ir or Python
☐ Copied SECRET_KEY value
☐ Know your Render app name
☐ Code pushed to GitHub

On Render Dashboard:
☐ Created Web Service
☐ Connected GitHub repo
☐ Set Build Command
☐ Set Start Command
☐ Clicked "Advanced"
☐ Added SECRET_KEY variable
☐ Added DEBUG = False variable
☐ Added ALLOWED_HOSTS variable
☐ Clicked "Create Web Service"
☐ Build completed successfully

After Deployment:
☐ Visit https://your-app.onrender.com/
☐ Homepage loads
☐ Courses load
☐ Signup works
☐ Static files visible (CSS/icons)
☐ Admin panel at /admin/ loads
☐ Create superuser in Shell
```

---

## 📞 QUICK REFERENCE

| Variable | Value | Notes |
|----------|-------|-------|
| SECRET_KEY | Generated key | Never share! |
| DEBUG | False | Production only |
| ALLOWED_HOSTS | your-app.onrender.com | Update if using custom domain |

---

**Your LMS is now properly configured for production! 🚀**
