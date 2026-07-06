# 📧 Health Chain Email System - User Guide

## ✅ What's Configured

- ✅ Google Gmail SMTP backend
- ✅ Individual patient email sending
- ✅ Bulk notifications for due vaccinations
- ✅ Email tracking and history
- ✅ Admin panel for email management

## 🚀 How to Use Email Features

### 1. Send Email to Single Patient

#### From Dashboard
1. Find the patient in "Recent Beneficiaries"
2. Click the **envelope icon** next to their name
3. Compose your message
4. Click **Send Email**
5. ✅ Email sent!

#### From Patient Detail Page
1. Go to **Beneficiary List**
2. Click on a patient name
3. Click **Send Email** button
4. Compose your message
5. Click **Send Email**
6. ✅ Email sent!

### 2. Send Bulk Notifications

Send emails to all patients due for vaccination in 2 days:

1. Click **Dashboard** → **Quick Actions**
2. Click **Send Notifications** button
3. Review number of patients to notify
4. Click **Send Notifications**
5. ✅ All emails sent!

### 3. View Sent Emails

#### In Dashboard
1. Click **Dashboard** → **Quick Actions**
2. Click **View Sent Emails**
3. Search and filter emails
4. Click **View** to see full email content

#### In Admin Panel
1. Go to `http://localhost:8000/admin/`
2. Click **Beneficiary Emails**
3. View all sent emails with filters

### 4. Email Templates

Health Chain automatically fills in these details:

```
Dear [Patient Name],

[Your custom message]

Vaccination Details:
- Vaccine Type: [Vaccine]
- Dose Number: [Dose]
- Vaccination Date: [Date]
- Next Due Date: [Next Date]

Please contact us if you have any questions.

Best regards,
Health Chain Team
```

## 📊 Features

### Send Options
- ✅ Customize subject line
- ✅ Customize message body
- ✅ Pre-filled patient information
- ✅ Send to single or multiple patients

### Tracking
- ✅ Track all sent emails
- ✅ See delivery status (Sent/Failed/Pending)
- ✅ View error messages for failed emails
- ✅ Search by patient name
- ✅ Filter by status

### Status Types
- **Sent** (✅) - Email successfully sent via Gmail
- **Failed** (❌) - Email attempt failed
- **Pending** (⏳) - Email queued (rare)

## 🔧 Configuration Steps

### Step 1: Get Gmail App Password
1. Visit: https://myaccount.google.com/apppasswords
2. Select: Mail & Windows Computer
3. Click: Generate
4. Copy: 16-character password

### Step 2: Update settings.py
Edit `healthchain/settings.py` line ~108:

```python
EMAIL_HOST_USER = 'your-email@gmail.com'        # Your Gmail
EMAIL_HOST_PASSWORD = 'xxxx xxxx xxxx xxxx'     # 16-char password
DEFAULT_FROM_EMAIL = 'your-email@gmail.com'     # Same as above
```

### Step 3: Test Configuration
Run in terminal:
```bash
python manage.py test_gmail your-email@gmail.com
```

### Step 4: Start Using
You're ready! Use the email features from the web interface.

## 🎯 Email Workflow

```
User Opens Email Form
        ↓
User Fills Subject & Message
        ↓
User Clicks "Send Email"
        ↓
Email Sent via Gmail SMTP
        ↓
Email Saved to Database
        ↓
Success Message Shown
        ↓
User Can View in "Sent Emails"
```

## 💡 Example Use Cases

### Use Case 1: Reminder for Due Vaccination
```
To: Patient Name
Subject: Vaccination Reminder - [Date]
Message: Dear [Name], your [Vaccine] vaccination 
is due on [Date]. Please visit us soon.
```

### Use Case 2: Bulk Notification
```
Status: All patients with due dates in 2 days
Sent: 5 emails
Recipients: Patients with upcoming vaccinations
```

### Use Case 3: Follow-up Email
```
To: Specific patient
Subject: Follow-up: [Vaccine] Vaccination
Message: Hi [Name], just checking if you've 
completed your [Vaccine] vaccination.
```

## ⚠️ Important Notes

1. **Gmail Credentials**: Use app password, NOT your regular password
2. **Security**: Keep your credentials confidential
3. **2FA Required**: You must enable 2-Factor Authentication first
4. **Delivery**: Emails may take a few seconds to appear in recipient inbox
5. **Spam**: If patients don't receive emails, check spam folder

## 🆘 Troubleshooting

### Issue: "Email not sending"
- ✓ Check Gmail credentials in settings.py
- ✓ Verify app password is 16 characters
- ✓ Restart Django server
- ✓ Check internet connection

### Issue: "Authentication failed"
- ✓ Use app password, not regular Gmail password
- ✓ Ensure 2-Factor Authentication is enabled
- ✓ Check spelling of email address

### Issue: "Connection timeout"
- ✓ Check firewall settings
- ✓ Verify port 587 is open
- ✓ Try connecting directly to gmail.com

## 📞 Support

For Gmail SMTP issues:
- See: GMAIL_SETUP.md (detailed guide)
- See: QUICK_GMAIL_SETUP.md (quick setup)
- Test: `python manage.py test_gmail your@email.com`

## 📈 Email Statistics

View your email usage in:
1. **Admin Panel** → Beneficiary Emails
2. **Dashboard** → View Sent Emails
3. **Sent Emails** page with filters and search

Filter by:
- Status (Sent/Failed/Pending)
- Date range
- Patient name
- Sender
