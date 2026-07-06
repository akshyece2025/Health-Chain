# 🚀 Health Chain - Quick Reference Guide

**Last Updated:** March 26, 2026  
**Version:** 1.0

---

## ⚡ Quick Start (30 seconds)

```bash
# 1. Install
pip install -r requirements.txt

# 2. Migrate
python manage.py migrate

# 3. Create admin
python manage.py createsuperuser

# 4. Run
python manage.py runserver

# 5. Open browser
# http://127.0.0.1:8000/
```

---

## 🔑 Key URLs

| Feature | URL | Access |
|---------|-----|--------|
| Login | `/` | Public |
| Dashboard | `/dashboard/` | Authenticated |
| Beneficiaries | `/beneficiaries/` | Authenticated |
| Add Beneficiary | `/beneficiaries/create/` | Authenticated |
| View Details | `/beneficiaries/{id}/` | Authenticated |
| Edit | `/beneficiaries/{id}/update/` | Authenticated |
| Delete | `/beneficiaries/{id}/delete/` | Authenticated |
| Certificate | `/beneficiaries/{id}/certificate/` | Authenticated |
| Generate Report | `/reports/generate/` | Authenticated |
| Analytics | `/analytics/` | Authenticated |
| Export Data | `/export/` | Authenticated |
| Admin Panel | `/admin/` | Staff only |

---

## 📝 Common Tasks

### Task 1: Add a Beneficiary

```
1. Click "Add Beneficiary" button
2. Fill required fields:
   - Name: (2+ characters)
   - Age: (0-150)
   - Vaccine: (select from dropdown)
   - Dose Number: (1, 2, 3...)
   - Vaccination Date: (YYYY-MM-DD)
   - Next Due Date: (after vaccination date)
3. Click "Create"
4. Success message appears
```

### Task 2: Search Beneficiaries

```
1. Go to "Beneficiaries" page
2. Use search box:
   - Search by name
   - Search by ID
   - Search by phone
3. Filter by vaccine type
4. Filter by age group
5. Click "Search"
6. Results paginated (10 per page)
```

### Task 3: Generate Certificate

```
1. Go to beneficiary detail page
2. Click "Download Certificate" button
3. .txt file downloads automatically
4. Certificate can be printed or archived
```

### Task 4: Generate Report

```
1. Click "Generate Report"
2. Select report type:
   - Monthly Summary
   - Vaccine Distribution
   - Age Group Analysis
   - Due Vaccinations
3. Optionally select month
4. Check "Include charts"
5. Click "Generate Report"
```

### Task 5: View Analytics

```
1. Click "Analytics" in sidebar
2. See 4 key statistics
3. View 3 interactive charts
4. View detailed statistics tables
5. Click "Export Data" to download CSV
```

---

## 🔐 Login Credentials

### Admin Account
- Username: `admin` (or your chosen username)
- Password: (created during setup)

### Create Test User

```bash
python manage.py shell
```

```python
from django.contrib.auth.models import User
User.objects.create_user('testuser', 'test@example.com', 'test123')
exit()
```

Login with:
- Username: `testuser`
- Password: `test123`

---

## 🐛 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| Port 8000 in use | Use: `python manage.py runserver 8001` |
| Database error | Run: `python manage.py migrate` |
| No beneficiaries | Click "Add Beneficiary" button |
| Charts not showing | Check Matplotlib installation |
| Static files broken | Run: `python manage.py collectstatic` |
| Permission denied | Login with superuser account |

---

## 📊 Data Fields Reference

### Beneficiary Record
- **Beneficiary ID** - Auto-generated, unique identifier
- **Name** - Full name (2+ characters required)
- **Age** - In years (0-150)
- **Email** - Optional
- **Phone** - Optional
- **Address** - Optional
- **Vaccine Type** - Selected from predefined list
- **Dose Number** - Sequence (1, 2, 3...)
- **Vaccination Date** - Date vaccine was given
- **Next Due Date** - Expected date of next dose
- **Notes** - Optional additional information

### Vaccine Types
Available vaccines:
- COVID-19
- Polio
- DPT
- Hepatitis-B
- MMR
- BCG
- Hepatitis-A
- Typhoid
- Varicella
- Japanese Encephalitis

### Age Groups (Auto-calculated)
- Infant: 0-1 years
- Toddler: 2-4 years
- Child: 5-12 years
- Adolescent: 13-17 years
- Adult: 18-59 years
- Senior: 60+ years

---

## 💾 Data Management

### Export Data
```
1. Click "Export Data" link
2. CSV file downloads automatically
3. Open in Excel, Sheets, or text editor
```

### Import Data
Manual entry via "Add Beneficiary" form

### Backup Database
```bash
# SQLite
copy db.sqlite3 db.sqlite3.backup
```

---

## 🎨 Dashboard Features

### Statistics Cards
- **Total Beneficiaries** - Count of all records
- **Total Vaccinations** - Count of vaccination events
- **Due Soon** - Vaccines due in next 7 days
- **Overdue** - Overdue vaccinations

### Charts
1. **Vaccine Distribution** - Bar chart showing vaccine counts
2. **Age Group Distribution** - Pie chart showing age groups
3. **Monthly Trends** - Line chart showing monthly trends

### Recent Beneficiaries
Table showing last 5 added beneficiaries

### Due Vaccinations Widget
List of vaccinations due in next 7 days with alert colors

---

## 🔍 Search & Filter

### Search By
- Beneficiary name (partial match)
- Beneficiary ID (contains)
- Phone number (contains)

### Filter By
- Vaccine type (exact match)
- Age group (range based)

### Pagination
- 10 results per page
- Navigate with pagination buttons
- Page number displayed

---

## 📋 Admin Panel (`/admin/`)

### Access
```
URL: http://127.0.0.1:8000/admin/
Username: admin account
Password: admin password
```

### Admin Features
- View all beneficiaries
- Filter by vaccine, date, age group
- Search by ID, name, phone
- Edit/delete records
- View reports
- Manage users
- View system logs

---

## 🎯 Menu Navigation

### Sidebar (Left)
- 🏠 Dashboard
- 👥 Beneficiaries
- ➕ Add Beneficiary
- 📄 Generate Report
- 📊 Analytics
- ⬇️ Export Data

### Top Navbar
- Health Chain Logo (home)
- User info
- Logout button

---

## 🔔 Alerts & Notifications

### Alert Types
- ✅ **Success** - Operation completed (green)
- ❌ **Error** - Operation failed (red)
- ⚠️ **Warning** - Due vaccinations (yellow)
- ℹ️ **Info** - General info (blue)

### Auto-dismiss
Alerts automatically disappear after 5 seconds

---

## 📱 Responsive Design

### Desktop (1200px+)
- Full sidebar visible
- All columns shown
- Normal layout

### Tablet (768px - 1199px)
- Sidebar toggleable
- Reduced columns
- Optimized for touch

### Mobile (< 768px)
- Hamburger menu
- Single column
- Touch-friendly buttons

---

## ⌨️ Keyboard Shortcuts (Planned)

| Shortcut | Action |
|----------|--------|
| `Ctrl+B` | Go to beneficiaries |
| `Ctrl+D` | Go to dashboard |
| `Ctrl+A` | Go to analytics |
| `Ctrl+R` | Generate report |
| `Ctrl+E` | Export data |

---

## 🔐 Security Tips

1. **Change Password** First time logging in
2. **Not Sharing** Admin credentials
3. **Regular Backups** Daily backup recommended
4. **HTTPS** Use in production deployment
5. **Firewall** Restrict access if possible

---

## 📞 Help & Support

### Documentation
- SETUP_GUIDE.md - Installation
- PROJECT_COMPLETE.md - Complete overview
- README.md - Project info

### Common Issues
See "Quick Troubleshooting" above

### Django Docs
https://docs.djangoproject.com/

---

## ✅ Verification

After first login, verify:
- [ ] Can view dashboard
- [ ] Can add beneficiary
- [ ] Can see list
- [ ] Can edit record
- [ ] Can generate certificate
- [ ] Can view analytics
- [ ] Can export data

---

## 🎯 Performance Tips

1. **Search** - Use specific terms for faster results
2. **Export** - Export at night for large datasets
3. **Charts** - Charts auto-refresh on dashboard
4. **Cache** - Browser caches static files
5. **Database** - SQLite good for <1M records

---

## 📊 Sample Data

### Create Sample Beneficiary
```
Name: John Doe
Age: 5
Vaccine: DPT
Dose: 1
Vaccination Date: 2026-01-15
Next Due Date: 2026-04-15
```

### Generate Sample Report
1. Click "Generate Report"
2. Select "Monthly Summary"
3. Click "Generate Report"

---

## 🌟 Pro Tips

1. **Bulk Add** - Use "Add Beneficiary" multiple times
2. **Export First** - Export data before bulk changes
3. **Archive Reports** - Save reports locally
4. **Check Due** - Review due vaccinations daily
5. **Search Filter** - Combine search + filter for precise results

---

## 🎓 Learning Path

### Beginner
1. Login to application
2. Add a beneficiary
3. View dashboard
4. Generate a report

### Intermediate
1. Search for beneficiaries
2. Edit a record
3. Generate certificate
4. View analytics

### Advanced
1. Generate custom reports
2. Export large datasets
3. Use admin panel
4. Manage users

---

## 📅 Useful Dates Reference

### Dose Intervals (Example - DPT)
- Dose 1: 6 weeks
- Dose 2: 6 weeks after dose 1
- Dose 3: 6 months after dose 2
- Booster 1: 1 year later
- Booster 2: 1 year after booster 1

---

**Version:** 1.0  
**Last Updated:** March 26, 2026  
**Status:** ✅ Complete

---

**For detailed help, see SETUP_GUIDE.md**  
**Questions? Check PROJECT_COMPLETE.md**