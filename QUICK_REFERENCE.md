# 🎓 LMS Quick Reference Card

## 📱 Access Points

| What | Where | What You Can Do |
|------|-------|-----------------|
| 🏠 Home Page | http://127.0.0.1:8000/ | Dashboard with stats |
| 📚 Courses | http://127.0.0.1:8000/courses/ | Browse & filter courses |
| 🎓 Course Details | http://127.0.0.1:8000/courses/[id]/ | View course info |
| ✍️ Enroll | http://127.0.0.1:8000/enroll/ | Enroll in course ⭐ |
| 📋 My Enrollments | http://127.0.0.1:8000/my-enrollments/ | Track enrollments |
| 🔐 Sign Up | http://127.0.0.1:8000/signup/ | Create account |
| 🔑 Login | http://127.0.0.1:8000/login/ | Sign in |
| 🚪 Logout | Via dropdown menu | Sign out |
| ⚙️ Admin | http://127.0.0.1:8000/admin/ | Admin dashboard |

---

## 🎯 Main Features

### 1️⃣ Authentication
```
Signup → Login → Browse Courses → Enroll → Track Status → Logout
```

### 2️⃣ Course Management
```
View Courses → Filter by Dept → See Details → Check Enrollment
```

### 3️⃣ Enrollment ⭐ (KEY FEATURE)
```
Enroll → Fill Form (Name/Semester/Dept/Course) → Submit → Pending → Approved ✓
```

### 4️⃣ Admin
```
Login as Admin → /admin/ → Manage Courses & Enrollments
```

---

## 🔧 Essential Commands

```bash
# Start server
python manage.py runserver

# Create admin
python manage.py createsuperuser

# Database setup
python manage.py migrate

# Add courses
python manage.py shell < populate_db.py

# Create fresh database
python manage.py migrate
python manage.py makemigrations courses
python manage.py migrate courses
python manage.py shell < populate_db.py
```

---

## 📊 Database Info

### Courses Table
- **11 courses** pre-loaded
- **5 departments**: CSE, ECE, ME, CE, EE
- **Each has**: Code, Name, Description, Instructor, Credits, Capacity

### Enrollments Table
- **Student name** ← Full name
- **Semester** ← 1-8 
- **Department** ← CSE/ECE/ME/CE/EE
- **Course** ← Which course
- **Status** ← Pending/Approved/Rejected

---

## 👥 User Roles

### 👤 Student
- ✅ View courses
- ✅ Enroll
- ✅ Track status
- ❌ Approve enrollments

### 👨‍💼 Admin
- ✅ All student features
- ✅ Manage courses
- ✅ Approve/reject enrollments
- ✅ View reports

---

## 🏗️ Project Structure

```
lms/
├── manage.py                 ← Start here
├── db.sqlite3                ← Your database
├── requirements.txt          ← Dependencies
├── lms_project/              ← Settings
├── courses/                  ← Main app
│   ├── models.py            ← Data structure
│   ├── views.py             ← Logic
│   ├── forms.py             ← Forms
│   └── admin.py             ← Admin config
└── templates/               ← HTML pages
    └── courses/
        ├── home.html
        ├── course_list.html
        ├── course_detail.html
        ├── enroll.html       ← KEY FORM ⭐
        └── ...
```

---

## 🎨 UI Features

- 🌐 Bootstrap 5 responsive design
- 📱 Mobile friendly
- 🎯 Clean navigation
- 📊 Status badges
- ⚡ Fast loading
- 🎨 Professional styling

---

## 🔒 Security

- 🔐 Password hashing
- 🛡️ CSRF protection
- 🔑 Login required for enrollment
- ✅ Duplicate enrollment prevention
- 🚨 Permission checks

---

## 📚 11 Sample Courses

| Department | Courses |
|-----------|---------|
| **CSE** | Data Structures, Database Systems, Web Dev |
| **ECE** | Digital Signals, Microcontrollers |
| **ME** | Thermodynamics, Manufacturing |
| **CE** | Structural Analysis, Concrete Tech |
| **EE** | Power Systems, Electric Machines |

---

## 💡 Common Tasks

### Create Superuser
```bash
python manage.py createsuperuser
Username: admin
Email: admin@example.com
Password: [choose one]
```

### Test Enrollment
1. Signup at `/signup/`
2. Go to `/enroll/`
3. Fill in details
4. Submit
5. Check `/my-enrollments/`

### Approve Enrollment (as admin)
1. Login to `/admin/`
2. Click "Enrollments"
3. Select pending enrollments
4. Choose "Approve"
5. Go

### Add New Course (as admin)
1. Go to `/admin/courses/course/`
2. Click "Add Course"
3. Fill form
4. Save

---

## 🆘 Troubleshooting

| Problem | Solution |
|---------|----------|
| Server won't start | Use `python manage.py runserver 8001` |
| No module django | Run `pip install -r requirements.txt` |
| Database error | Run `python manage.py migrate` |
| Can't enroll | Must be logged in |
| Form won't submit | Check all fields filled |

---

## 📞 Get Help

| Need | File |
|------|------|
| Quick start | QUICKSTART.md |
| Full docs | README.md |
| Troubleshooting | FAQ.md |
| Project details | IMPLEMENTATION_SUMMARY.md |

---

## ✅ Verification Checklist

- [ ] Server runs at http://127.0.0.1:8000/
- [ ] Home page shows stats
- [ ] Can view courses
- [ ] Can filter by department
- [ ] Can sign up
- [ ] Can login/logout
- [ ] Can submit enrollment form
- [ ] Can view "My Enrollments"
- [ ] Can access admin panel
- [ ] Admin can approve enrollments

---

## 🎯 Key Stats

| Metric | Value |
|--------|-------|
| Django Version | 5.2.8 |
| Python Min Version | 3.8+ |
| Database | SQLite |
| Courses Loaded | 11 |
| Departments | 5 |
| Semesters | 8 |
| Templates | 8 |
| Views | 7 |

---

## 🚀 Your Next Steps

1. Create superuser: `python manage.py createsuperuser`
2. Access: http://127.0.0.1:8000/
3. Test signup/login
4. Try enrollment form
5. Approve in admin panel
6. Customize templates
7. Add more features

---

**Everything is ready! Start exploring! 🎓**
