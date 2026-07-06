# 🏥 Health Chain - Complete Setup & Deployment Guide

**Version:** 1.0  
**Date:** March 26, 2026  
**Status:** Production Ready

---

## 📋 Table of Contents

1. [System Requirements](#system-requirements)
2. [Installation Steps](#installation-steps)
3. [Database Setup](#database-setup)
4. [Running the Application](#running-the-application)
5. [Creating Admin Account](#creating-admin-account)
6. [Features Overview](#features-overview)
7. [Troubleshooting](#troubleshooting)
8. [Project Structure](#project-structure)

---

## 🖥️ System Requirements

### Minimum Requirements:
- **Python:** 3.9 or higher
- **RAM:** 2GB minimum (4GB recommended)
- **Storage:** 1GB free space
- **OS:** Windows, macOS, or Linux

### Required Software:
- Python 3.9+
- pip (Python package manager)
- Git (for version control)
- Visual Studio Code or any IDE (optional)

### Optional:
- MongoDB (for production; SQLite is used by default)
- PostgreSQL (for advanced users)

---

## 📦 Installation Steps

### Step 1: Navigate to Project Directory

```bash
cd "c:\Users\hp\OneDrive\Desktop\Health Chain"
```

### Step 2: Create Virtual Environment (Recommended)

**Windows (PowerShell):**
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Expected Output:**
```
Successfully installed Django-6.0.3
Successfully installed pymongo-4.6.0
Successfully installed pandas-2.0.3
Successfully installed matplotlib-3.7.2
...
```

### Step 4: Verify Installation

```bash
python manage.py --version
```

**Expected:** `6.0.3`

---

## 🗄️ Database Setup

### Setup 1: SQLite (Default - No Configuration Needed)

SQLite is already configured. The database file will be created automatically:

```bash
python manage.py migrate
```

**Output:**
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions, core
Running migrations:
  Applying admin.0001_initial... OK
  Applying auth.0001_initial... OK
  ...
  Applying core.0001_initial... OK
```

### Setup 2: MongoDB (Optional - Production)

If you want to use MongoDB:

1. **Install MongoDB:**
   - Download from: https://www.mongodb.com/try/download/community
   - Follow installation guide for your OS

2. **Update settings.py:**
   ```python
   MONGO_DB_URL = 'mongodb://localhost:27017/health_chain'
   ```

3. **Verify MongoDB is Running:**
   ```bash
   mongosh  # Open MongoDB shell
   ```

---

## 🚀 Running the Application

### Step 1: Run Migrations

```bash
python manage.py migrate
```

### Step 2: Create Superuser Account

```bash
python manage.py createsuperuser
```

**When prompted:**
```
Username: admin
Email: admin@example.com
Password: ••••••••
Password (again): ••••••••
Superuser created successfully.
```

### Step 3: Start Development Server

```bash
python manage.py runserver
```

**Expected Output:**
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

### Step 4: Access Application

Open your browser and go to:
```
http://127.0.0.1:8000/
```

Login with your superuser credentials:
- **Username:** admin
- **Password:** (your chosen password)

---

## 🔐 Creating Admin Account

### Option 1: During Setup (Recommended)

```bash
python manage.py createsuperuser
```

### Option 2: Using Django Shell

```bash
python manage.py shell
```

Then paste:
```python
from django.contrib.auth.models import User
User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
exit()
```

### Option 3: Via Admin Interface

1. Login as an existing admin
2. Go to `/admin/auth/user/`
3. Click "Add User"
4. Fill in details and check "Staff status" and "Superuser status"

---

## 🎯 Features Overview

### 1. **Authentication**
- ✅ Secure login/logout
- ✅ User session management
- ✅ Permission-based access

### 2. **Dashboard**
- ✅ Real-time statistics
- ✅ Interactive charts (Matplotlib)
- ✅ Quick actions
- ✅ Recent beneficiaries display

### 3. **Beneficiary Management (CRUD)**
- ✅ **Create:** Add new vaccination records
- ✅ **Read:** View all beneficiaries with search & filter
- ✅ **Update:** Edit existing records
- ✅ **Delete:** Remove records with confirmation

### 4. **Reports & Certificates**
- ✅ Generate vaccination certificates
- ✅ Create comprehensive reports
- ✅ Export data to CSV

### 5. **Analytics**
- ✅ Vaccine distribution analysis
- ✅ Age group statistics
- ✅ Monthly trends visualization
- ✅ Overdue vaccination alerts

### 6. **Data Management**
- ✅ CSV import/export
- ✅ Data backup
- ✅ Bulk operations

---

## 📊 Sample Workflow

### Workflow 1: Add a Beneficiary

1. Click **"Add Beneficiary"** button
2. Fill in the form:
   - Name: John Doe
   - Age: 5
   - Vaccine: DPT
   - Dose: 1
   - Vaccination Date: 2026-01-15
   - Next Due: 2026-04-15
3. Click **"Create"**
4. Confirmation message appears

### Workflow 2: Generate Certificate

1. Go to **"Beneficiaries"**
2. Click on a beneficiary name
3. Click **"Download Certificate"**
4. Certificate `.txt` file is downloaded

### Workflow 3: View Analytics

1. Click **"Analytics"** in sidebar
2. View charts for:
   - Vaccine distribution
   - Age groups
   - Monthly trends
3. Click **"Generate Report"** for detailed analysis

---

## 🐛 Troubleshooting

### Issue 1: Port 8000 Already in Use

**Error:** `Error: That port is already in use.`

**Solution:**
```bash
# Find process using port 8000
netstat -ano | findstr :8000

# Kill the process (Windows)
taskkill /PID <PID> /F

# Or use different port
python manage.py runserver 8001
```

### Issue 2: Module Not Found

**Error:** `ModuleNotFoundError: No module named 'django'`

**Solution:**
```bash
# Ensure virtual environment is activated
.\venv\Scripts\Activate.ps1  # Windows

# Reinstall requirements
pip install --upgrade pip
pip install -r requirements.txt
```

### Issue 3: Database Migration Error

**Error:** `django.db.migrations.exceptions.MigrationConflict`

**Solution:**
```bash
# Back up existing database
copy db.sqlite3 db.sqlite3.bak

# Reset migrations (WARNING: Clears all data)
python manage.py migrate zero core
python manage.py migrate
```

### Issue 4: Matplotlib Error

**Error:** `ModuleNotFoundError: No module named 'matplotlib'`

**Solution:**
```bash
pip install matplotlib==3.7.2
```

### Issue 5: Static Files Not Loading

**Error:** 404 errors for CSS/JS files

**Solution:**
```bash
# Collect static files
python manage.py collectstatic --no-input
```

---

## 📁 Project Structure

```
Health Chain/
├── healthchain/                 # Main Django project
│   ├── settings.py             # Configuration
│   ├── urls.py                 # URL routing
│   ├── wsgi.py                 # WSGI config
│   └── asgi.py                 # ASGI config
│
├── core/                        # Main application
│   ├── models.py               # Database models
│   ├── views.py                # Business logic
│   ├── forms.py                # Form definitions
│   ├── urls.py                 # App URLs
│   ├── admin.py                # Admin customization
│   ├── utils.py                # Utility functions
│   ├── migrations/             # Database migrations
│   ├── templates/              # HTML templates
│   │   └── core/
│   │       ├── base.html       # Base template
│   │       ├── login.html      # Login page
│   │       ├── dashboard.html  # Dashboard
│   │       ├── beneficiary_list.html
│   │       ├── beneficiary_form.html
│   │       └── ...
│   └── static/                 # CSS, JS, images
│
├── media/                       # User uploads
│   ├── certificates/           # Generated certificates
│   └── reports/                # Generated reports
│
├── manage.py                    # Django management
├── requirements.txt             # Dependencies
├── db.sqlite3                   # SQLite database
└── README.md                    # Project documentation
```

---

## 🔧 Configuration Files

### settings.py

Key configurations:

```python
# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Pagination
PAGINATION_SIZE = 10

# Allowed Hosts
ALLOWED_HOSTS = ['*']  # Change for production

# DEBUG
DEBUG = True  # Set to False in production
```

### urls.py (Main)

```python
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
]
```

---

## 🌐 Deployment (Production)

### Steps for Production Deployment:

1. **Update settings.py:**
   ```python
   DEBUG = False
   ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
   ```

2. **Use PostgreSQL instead of SQLite:**
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'healthchain',
           'USER': 'postgres',
           'PASSWORD': '••••••••',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

3. **Collect static files:**
   ```bash
   python manage.py collectstatic
   ```

4. **Use production WSGI server:**
   ```bash
   pip install gunicorn
   gunicorn healthchain.wsgi
   ```

5. **Set up SSL/HTTPS** using Nginx or Apache

---

## 📞 Support & Documentation

- **Django Documentation:** https://docs.djangoproject.com/
- **Bootstrap Documentation:** https://getbootstrap.com/docs/
- **Chart.js:** https://www.chartjs.org/docs/
- **Font Awesome Icons:** https://fontawesome.com/icons

---

## ✅ Verification Checklist

After installation, verify everything is working:

- [ ] Application starts without errors
- [ ] Can login with admin credentials
- [ ] Dashboard displays correctly
- [ ] Can add a beneficiary
- [ ] Can view beneficiary list
- [ ] Charts display on dashboard
- [ ] Can generate certificate
- [ ] Can generate report
- [ ] Analytics page loads
- [ ] Can export data to CSV

---

## 🎉 You're All Set!

Your Health Chain application is now ready to use. Happy vaccination tracking! 💉✨

For issues or questions, refer to the troubleshooting section above or check the project documentation.

---

**Last Updated:** March 26, 2026  
**Status:** Production Ready  
**Version:** 1.0