# 📧 Quick Gmail Setup for Health Chain - 5 Minutes!

## ⚡ Fast Setup Steps

### 1️⃣ Enable 2-Factor Authentication (2 minutes)
```
1. Go to: https://myaccount.google.com
2. Click: Security
3. Find: 2-Step Verification
4. Click: Enable → Follow steps with your phone
```

### 2️⃣ Create App Password (1 minute)
```
1. Go to: https://myaccount.google.com/apppasswords
2. Select: Mail
3. Select: Windows Computer
4. Click: Generate
5. Copy: The 16-character password shown
```

### 3️⃣ Update Health Chain (1 minute)

Open: `healthchain/settings.py` (around line 103)

Find these lines:
```python
EMAIL_HOST_USER = 'your-gmail@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
DEFAULT_FROM_EMAIL = 'your-gmail@gmail.com'
```

Replace with:
```python
EMAIL_HOST_USER = 'your.email@gmail.com'          # ← Your Gmail
EMAIL_HOST_PASSWORD = 'abcd efgh ijkl mnop'       # ← 16-char password (keep spaces)
DEFAULT_FROM_EMAIL = 'your.email@gmail.com'       # ← Your Gmail
```

### 4️⃣ Test It (1 minute)

Run in Terminal:
```bash
python manage.py test_gmail your-test-email@gmail.com
```

Or manually:
```bash
python manage.py shell
```

Then paste:
```python
from django.core.mail import send_mail
from django.conf import settings

send_mail(
    subject='Test',
    message='Hello from Health Chain!',
    from_email=settings.EMAIL_HOST_USER,
    recipient_list=['your-email@gmail.com'],
    fail_silently=False,
)
print("✓ Email sent!")
```

## 🎉 Done!

Your emails are now ready to send! You can:
- Send emails to individual patients
- Send bulk notifications
- Track all sent emails

## ⚠️ Common Issues

| Issue | Solution |
|-------|----------|
| "Invalid login" | Check app password is correct (16 chars) |
| "Connection refused" | Check internet, port 587 might be blocked |
| "Account not found" | Double-check Gmail address |
| Email not sending | Restart Django: `python manage.py runserver` |

## 🔐 Security Reminder

- Use **App Password** (generated above), NOT your regular password
- Never share your app password
- Keep `settings.py` private
