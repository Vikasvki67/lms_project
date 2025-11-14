# ❓ LMS - FAQs & Troubleshooting

## ❓ Frequently Asked Questions

### Q1: How do I start using the LMS?
**A:** 
1. The server is already running at http://127.0.0.1:8000/
2. Create a superuser: `python manage.py createsuperuser`
3. Go to http://127.0.0.1:8000/signup/ to create a student account
4. Start exploring!

### Q2: What are the default login credentials?
**A:** There are no default credentials. You must create:
- **Superuser** (admin): Created with `python manage.py createsuperuser`
- **Student accounts**: Created via /signup/ page

### Q3: How do I access the admin panel?
**A:** 
- Navigate to: http://127.0.0.1:8000/admin/
- Login with superuser credentials
- Can manage courses and enrollments

### Q4: How do I add a new course?
**A:** Two ways:
1. **Via Admin Panel**: 
   - Login to /admin/
   - Click "Courses" → "Add Course"
   - Fill in details

2. **Via Django Shell**:
   ```bash
   python manage.py shell
   from courses.models import Course
   Course.objects.create(code='CSE401', name='AI', ...)
   ```

### Q5: What if I forgot my admin password?
**A:** Create a new superuser:
```bash
python manage.py createsuperuser
```

### Q6: Can I change the database?
**A:** Yes, edit `lms_project/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',  # Change this
        'NAME': 'lms_db',
        'USER': 'postgres',
        'PASSWORD': 'password',
        'HOST': 'localhost',
    }
}
```

### Q7: How do I add more fields to enrollment?
**A:**
1. Edit `courses/models.py` - Add field to Enrollment model
2. Run: `python manage.py makemigrations`
3. Run: `python manage.py migrate`
4. Edit `courses/forms.py` - Add field to EnrollmentForm
5. Update templates as needed

### Q8: Can multiple students enroll in same course?
**A:** Yes! That's the whole point. The system prevents **duplicate** enrollments (same student can't enroll twice in same course).

### Q9: How do I deploy to production?
**A:** 
1. Set `DEBUG = False` in settings.py
2. Generate new SECRET_KEY
3. Install: `pip install gunicorn`
4. Run: `gunicorn lms_project.wsgi`
5. Use reverse proxy (Nginx)
6. Use PostgreSQL database
7. Configure HTTPS

### Q10: Where is the database file?
**A:** `c:\Users\User\Desktop\LMS\lms\db.sqlite3`
- This is a SQLite database file
- Contains all users, courses, and enrollments
- Delete to reset (then run migrations and populate_db.py)

---

## 🐛 Troubleshooting

### Issue 1: Server won't start - "Port already in use"
**Solution:**
```bash
# Use a different port
python manage.py runserver 8001
# Or kill the process using port 8000
```

### Issue 2: "No module named 'django'"
**Solution:**
```bash
pip install -r requirements.txt
```

### Issue 3: Database error - "no such table"
**Solution:**
```bash
python manage.py migrate
python manage.py makemigrations courses
python manage.py migrate courses
```

### Issue 4: Static files not loading (CSS styling broken)
**Solution:**
```bash
mkdir static
python manage.py collectstatic --noinput
```

### Issue 5: "You are not authenticated"
**Solution:**
- Sign up at `/signup/` to create an account
- Login at `/login/` with your credentials
- Some pages require login

### Issue 6: Can't upload course image
**Solution:**
```bash
# Create media directory
mkdir media
# Ensure write permissions
```

### Issue 7: "CSRF verification failed"
**Solution:**
- Ensure `{% csrf_token %}` is in all POST forms
- Check that MIDDLEWARE includes CsrfViewMiddleware
- Clear browser cookies if persistent

### Issue 8: Form won't submit - error messages not clear
**Solution:**
- Check browser console (F12)
- Look at Django server logs
- Verify all required fields are filled
- Check form validation in forms.py

### Issue 9: Migrations not working
**Solution:**
```bash
# Reset migrations completely
# 1. Backup db.sqlite3
# 2. Delete db.sqlite3
# 3. Delete courses/migrations/*.py (except __init__.py)
# 4. Then:
python manage.py makemigrations courses
python manage.py migrate
python manage.py shell < populate_db.py
```

### Issue 10: Template not found error
**Solution:**
- Check spelling of template filename
- Ensure templates folder exists
- Check TEMPLATES setting in settings.py
- Verify APP_DIRS = True

---

## 🔍 Debugging Tips

### Enable Debug Logging
```python
# Add to settings.py
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'DEBUG',
    },
}
```

### Check Database State
```bash
python manage.py dbshell
```
Then SQL commands like:
```sql
SELECT * FROM courses_course;
SELECT * FROM courses_enrollment;
SELECT * FROM auth_user;
```

### Test Email (Development)
```python
# In settings.py, email goes to console:
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

### Django Shell for Testing
```bash
python manage.py shell

# Then:
from courses.models import Course
courses = Course.objects.all()
for course in courses:
    print(course.name, "-", course.enrollment_count())
```

---

## 📋 Common Tasks

### Task: Reset Admin Password
```bash
python manage.py changepassword admin
```

### Task: Delete All Enrollments
```bash
python manage.py shell
from courses.models import Enrollment
Enrollment.objects.all().delete()
```

### Task: View All Users
```bash
python manage.py shell
from django.contrib.auth.models import User
users = User.objects.all()
for user in users:
    print(user.username, user.email)
```

### Task: Bulk Approve Enrollments
```bash
# Via Admin Panel:
# 1. Go to /admin/courses/enrollment/
# 2. Check pending enrollments
# 3. Select all
# 4. Choose "Approve selected enrollments"
# 5. Go
```

### Task: Export Course List
```bash
python manage.py shell
from courses.models import Course
for course in Course.objects.all():
    print(f"{course.code},{course.name},{course.department}")
```

### Task: Check Enrollment Status
```bash
python manage.py shell
from courses.models import Enrollment
enrollments = Enrollment.objects.filter(status='pending')
for e in enrollments:
    print(f"{e.student_name} - {e.course.code}: {e.status}")
```

---

## 🔐 Security Checklist

Before production, verify:

- [ ] `DEBUG = False` in settings.py
- [ ] New `SECRET_KEY` generated
- [ ] Domain added to `ALLOWED_HOSTS`
- [ ] HTTPS configured
- [ ] PostgreSQL/MySQL database used
- [ ] Environment variables for secrets
- [ ] CSRF middleware enabled
- [ ] Password validators enabled
- [ ] SECURE_SSL_REDIRECT = True
- [ ] SESSION_COOKIE_SECURE = True
- [ ] Regular backups scheduled

---

## 💾 Backup & Restore

### Backup Database
```bash
# Copy db.sqlite3
copy db.sqlite3 db.sqlite3.backup

# Or export SQL
python manage.py dumpdata > backup.json
```

### Restore Database
```bash
# Copy backup
copy db.sqlite3.backup db.sqlite3

# Or import JSON
python manage.py loaddata backup.json
```

---

## 🚀 Performance Tips

1. **Use select_related()** for foreign keys:
```python
enrollments = Enrollment.objects.select_related('course', 'student')
```

2. **Use prefetch_related()** for reverse relations:
```python
courses = Course.objects.prefetch_related('enrollment_set')
```

3. **Add indexes** for frequently queried fields:
```python
class Enrollment(models.Model):
    course = models.ForeignKey(Course, db_index=True, ...)
```

4. **Cache static files** in production

5. **Use pagination** for large datasets

---

## 📊 Monitoring

### Check Django Logs
- Look in terminal where runserver is running
- Format: `[timestamp] "METHOD /path/" status_code`

### Database Queries
```python
from django.db import connection
from django.test.utils import CaptureQueriesContext

with CaptureQueriesContext(connection) as ctx:
    # Your code here
    enrollments = Enrollment.objects.all()

print(f"Queries: {len(ctx)}")
for query in ctx:
    print(query['sql'])
```

---

## 📞 Getting Help

1. **Check Documentation**: README.md, QUICKSTART.md, SETUP.md
2. **Django Docs**: https://docs.djangoproject.com/
3. **Python Docs**: https://docs.python.org/3/
4. **Bootstrap Docs**: https://getbootstrap.com/docs/
5. **Stack Overflow**: Tag questions with [django]

---

## ✅ Verification Checklist

After setup, verify these work:

- [ ] Server starts: `python manage.py runserver`
- [ ] Homepage loads: http://127.0.0.1:8000/
- [ ] Sign up works: Create new account
- [ ] Login works: Login with credentials
- [ ] Courses display: /courses/ shows 11 courses
- [ ] Course detail: Click on a course
- [ ] Enrollment works: Submit enrollment form
- [ ] My Enrollments: See submitted enrollment
- [ ] Admin access: /admin/ with superuser
- [ ] Approve enrollment: Admin approves submission

---

## 🎯 What to do if stuck

1. **Check server logs** - Red errors usually tell the problem
2. **Read error message carefully** - They're usually helpful
3. **Check file paths** - Ensure files exist in right locations
4. **Verify database** - Run `python manage.py migrate`
5. **Clear cache** - Browser cache might be outdated
6. **Try fresh shell** - Kill terminal and restart
7. **Check Python version** - Must be 3.8+
8. **Review settings.py** - Check configuration

---

## 💡 Pro Tips

1. Use `python manage.py runserver 0.0.0.0:8000` to access from other machines
2. Use `python manage.py shell_plus` (if django-extensions installed) for better shell
3. Use `django-debug-toolbar` for development to see queries
4. Use `black` to auto-format Python code
5. Use `flake8` to check code quality
6. Use `pytest-django` for better testing

---

## 📚 Resource Links

- **Django Docs**: https://docs.djangoproject.com/en/5.2/
- **Bootstrap 5**: https://getbootstrap.com/docs/5.0/
- **Font Awesome**: https://fontawesome.com/icons
- **SQLite**: https://www.sqlite.org/docs.html
- **Python**: https://docs.python.org/3/
- **Git**: https://git-scm.com/doc

---

**Still stuck? Review the documentation files or start with QUICKSTART.md!** 🚀
