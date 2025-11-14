# LMS - Learning Management System

A Django-based Learning Management System for engineering colleges with user authentication, course management, and enrollment functionality.

## Features

✅ **User Authentication**
- Sign up / Registration
- Sign in / Login
- Logout functionality
- User profile management

✅ **Course Management**
- Browse all engineering courses
- Filter courses by department
- View detailed course information
- Course instructor and capacity information

✅ **Enrollment System**
- Enroll in courses with validation
- Enrollment form with Name, Semester, Department, and Course selection
- Enrollment status tracking (Pending, Approved, Rejected)
- View enrollment history

✅ **Departments**
- Computer Science and Engineering (CSE)
- Electronics and Communication Engineering (ECE)
- Mechanical Engineering (ME)
- Civil Engineering (CE)
- Electrical Engineering (EE)

## Project Structure

```
lms/
├── manage.py                    # Django management script
├── requirements.txt             # Python dependencies
├── db.sqlite3                   # SQLite database
├── populate_db.py               # Script to populate sample data
│
├── lms_project/                 # Main project settings
│   ├── __init__.py
│   ├── settings.py              # Django settings
│   ├── urls.py                  # URL routing
│   ├── asgi.py                  # ASGI configuration
│   └── wsgi.py                  # WSGI configuration
│
├── courses/                     # Django app for courses
│   ├── migrations/              # Database migrations
│   ├── __init__.py
│   ├── admin.py                 # Django admin configuration
│   ├── apps.py                  # App configuration
│   ├── forms.py                 # Django forms
│   ├── models.py                # Database models
│   ├── tests.py                 # Unit tests
│   └── views.py                 # View functions
│
└── templates/                   # HTML templates
    ├── base.html                # Base template with navigation
    └── courses/
        ├── home.html            # Home page
        ├── signup.html          # User signup
        ├── login.html           # User login
        ├── course_list.html     # List all courses
        ├── course_detail.html   # Course details
        ├── enroll.html          # Enrollment form
        ├── enrollment_detail.html  # Enrollment details
        └── my_enrollments.html  # User's enrollments
```

## Installation & Setup

### 1. Prerequisites
- Python 3.8+
- pip (Python package manager)

### 2. Clone/Navigate to Project
```bash
cd c:\Users\User\Desktop\LMS\lms
```

### 3. Create Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Apply Database Migrations
```bash
python manage.py migrate
```

### 6. Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account. Use these credentials to access the admin panel at `/admin/`

### 7. Populate Database with Sample Data
```bash
python manage.py shell < populate_db.py
```

This will create 11 sample engineering courses across 5 departments.

### 8. Run Development Server
```bash
python manage.py runserver
```

The application will be available at: **http://127.0.0.1:8000/**

## Usage Guide

### For Students

1. **Create Account**
   - Click "Sign Up" on the home page
   - Fill in your details (First Name, Last Name, Email, Username, Password)
   - Click "Create Account"

2. **Browse Courses**
   - Click "Courses" in the navigation bar
   - Filter by department if desired
   - Click "View Details" on any course

3. **Enroll in Course**
   - From course detail page, click "Enroll Now" or go to "Enroll" menu
   - Fill in enrollment form:
     - Full Name
     - Semester (1-8)
     - Department
     - Course to enroll
   - Submit the form
   - Wait for admin approval

4. **View My Enrollments**
   - Click "My Enrollments" to see all your enrollments
   - View enrollment status (Pending, Approved, Rejected)
   - Click "View" to see detailed enrollment information

### For Administrators

1. **Access Admin Panel**
   - Navigate to: http://127.0.0.1:8000/admin/
   - Login with superuser credentials

2. **Manage Courses**
   - Add, edit, or delete courses
   - View course enrollment statistics

3. **Manage Enrollments**
   - View all pending enrollments
   - Approve or reject enrollments
   - Bulk actions available

## Database Models

### Course Model
- `code` - Course code (unique)
- `name` - Course name
- `description` - Course description
- `department` - Department (CSE, ECE, ME, CE, EE)
- `credits` - Credit hours
- `instructor` - Instructor name
- `capacity` - Maximum students
- `image` - Course image (optional)
- `created_at` - Creation timestamp
- `updated_at` - Update timestamp

### Enrollment Model
- `student` - Foreign key to User
- `course` - Foreign key to Course
- `student_name` - Student full name
- `semester` - Semester (1-8)
- `department` - Department
- `status` - Enrollment status (pending, approved, rejected)
- `enrolled_at` - Enrollment timestamp
- `updated_at` - Update timestamp

## Key Features Explanation

### Authentication System
- Built on Django's built-in User model
- Secure password hashing
- Login required decorators for protected views
- Automatic redirect to login page for unauthorized access

### Course Management
- Courses filtered by engineering departments
- Capacity management to prevent over-enrollment
- Real-time enrollment count
- Course instructor information

### Enrollment Workflow
1. Student fills enrollment form with required details
2. Enrollment created with "pending" status
3. Administrator reviews and approves/rejects
4. Student can track enrollment status

## Customization

### Add More Courses
Edit `populate_db.py` and add course dictionaries to the `courses_data` list, then run:
```bash
python manage.py shell < populate_db.py
```

### Change Styling
Edit CSS in `templates/base.html` in the `<style>` section. The system uses Bootstrap 5.

### Add More Fields
1. Edit `courses/models.py`
2. Create new migration: `python manage.py makemigrations`
3. Apply migration: `python manage.py migrate`
4. Update forms in `courses/forms.py`
5. Update templates as needed

## Troubleshooting

### Database Issues
```bash
# Delete migrations (except __init__.py) and db.sqlite3
# Then run:
python manage.py makemigrations courses
python manage.py migrate
```

### Static Files Warning
```bash
# Create the static directory
mkdir static
python manage.py collectstatic
```

### Port Already in Use
```bash
# Use a different port
python manage.py runserver 8001
```

## Dependencies

- **Django 4.2.7** - Web framework
- **Pillow 10.1.0** - Image processing
- **python-decouple 3.8** - Environment configuration

See `requirements.txt` for full list.

## Security Notes

⚠️ **For Development Only** - This project is configured for development. For production:

1. Change `SECRET_KEY` in settings.py
2. Set `DEBUG = False`
3. Add your domain to `ALLOWED_HOSTS`
4. Use environment variables for sensitive data
5. Use a production database (PostgreSQL, MySQL)
6. Configure HTTPS
7. Use a production WSGI server (Gunicorn, uWSGI)

## License

This project is for educational purposes.

## Support

For issues or questions, contact the development team.

---

**Happy Learning! 📚**
