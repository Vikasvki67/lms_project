# LMS - Quick Start Guide

## 🚀 Getting Started in 5 Minutes

### Step 1: Create Superuser (Admin Account)
```bash
cd c:\Users\User\Desktop\LMS\lms
python manage.py createsuperuser
```

When prompted, enter:
- **Username**: admin
- **Email**: admin@example.com
- **Password**: Choose a secure password (e.g., admin123)

### Step 2: Start Development Server
```bash
python manage.py runserver
```

You should see:
```
Django version 4.2.7
Starting development server at http://127.0.0.1:8000/
```

### Step 3: Access the Application

#### Main Website
- **Home Page**: http://127.0.0.1:8000/
- **Courses**: http://127.0.0.1:8000/courses/
- **Enrollment**: http://127.0.0.1:8000/enroll/

#### Admin Panel
- **URL**: http://127.0.0.1:8000/admin/
- **Username**: admin
- **Password**: (your chosen password)

## 📚 Testing the LMS

### Test as Admin
1. Go to http://127.0.0.1:8000/admin/
2. Login with superuser credentials
3. View and manage courses
4. Review and approve/reject enrollments

### Test as Student
1. Create a new account at http://127.0.0.1:8000/signup/
2. Login with the new account
3. Browse courses
4. Click "Enroll" and submit enrollment form
5. Go to "My Enrollments" to track status

## 🎯 Sample Test Data

The database is pre-populated with 11 engineering courses:

### Computer Science (CSE)
- CSE301: Data Structures and Algorithms
- CSE302: Database Management Systems
- CSE303: Web Development

### Electronics (ECE)
- ECE301: Digital Signal Processing
- ECE302: Microcontroller Design

### Mechanical (ME)
- ME301: Thermodynamics
- ME302: Manufacturing Processes

### Civil (CE)
- CE301: Structural Analysis
- CE302: Concrete Technology

### Electrical (EE)
- EE301: Power Systems
- EE302: Electric Machines

## 🔑 Key Features to Try

### 1. Authentication
- ✅ Sign Up with validation
- ✅ Login/Logout
- ✅ Password confirmation

### 2. Course Management
- ✅ Browse all courses
- ✅ Filter by department
- ✅ View course details
- ✅ See current enrollment

### 3. Enrollment System
- ✅ Enroll with name, semester, department
- ✅ View enrollment status
- ✅ Admin approval workflow
- ✅ Prevent duplicate enrollments

## 🛠️ Common Commands

```bash
# Run development server
python manage.py runserver

# Create superuser
python manage.py createsuperuser

# Create app migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Django shell
python manage.py shell

# Collect static files (production)
python manage.py collectstatic

# Run tests
python manage.py test
```

## 📝 File Structure Quick Reference

- `manage.py` - Django command-line utility
- `lms_project/` - Main project configuration
- `courses/` - Main app with models, views, forms
- `templates/` - HTML templates
- `db.sqlite3` - SQLite database
- `requirements.txt` - Python dependencies

## 🐛 Troubleshooting

### Port 8000 Already in Use
```bash
python manage.py runserver 8001
```

### Database Error
```bash
# Reset database
python manage.py migrate --run-syncdb
```

### Static Files Warning
```bash
mkdir static
python manage.py collectstatic --noinput
```

## 📖 Next Steps

1. **Explore Admin Panel** - Manage courses and enrollments
2. **Test Different User Roles** - Create multiple test accounts
3. **Customize Templates** - Modify HTML/CSS in the templates folder
4. **Add Features** - Extend models and views as needed
5. **Deploy** - Use the production settings guide in README.md

## ✨ Frontend Preview

The LMS features:
- 🎨 Bootstrap 5 responsive design
- 📱 Mobile-friendly interface
- 🔐 Secure authentication
- 📊 Real-time enrollment tracking
- 🎓 Professional academic interface

Enjoy using the LMS! Happy Learning! 📚
