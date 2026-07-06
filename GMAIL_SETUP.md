# Google SMTP Email Setup Guide for Health Chain

## 📧 How to Set Up Gmail SMTP

Follow these steps to enable email sending through Gmail:

### Step 1: Enable 2-Factor Authentication (Required)

1. Go to your Google Account: https://myaccount.google.com
2. Click **Security** in the left menu
3. Scroll down to **How you sign in to Google**
4. Click **2-Step Verification**
5. Follow the steps to enable 2FA (you'll need your phone)

### Step 2: Create an App Password

1. Go to https://myaccount.google.com/apppasswords
2. Select **Mail** from the app dropdown
3. Select **Windows Computer** (or your device) from the device dropdown
4. Click **Generate**
5. Copy the 16-character password shown (without spaces)

### Step 3: Configure Health Chain Settings

1. Open `healthchain/settings.py`
2. Find the **Email Configuration** section (around line 103)
3. Replace these values:

```python
EMAIL_HOST_USER = 'your-gmail@gmail.com'  # ← Your Gmail address
EMAIL_HOST_PASSWORD = 'xxxx xxxx xxxx xxxx'  # ← 16-char app password (without spaces)
DEFAULT_FROM_EMAIL = 'your-gmail@gmail.com'  # ← Your Gmail address
```

Example:
```python
EMAIL_HOST_USER = 'john.doe.healthchain@gmail.com'
EMAIL_HOST_PASSWORD = 'abcdefghijklmnop'
DEFAULT_FROM_EMAIL = 'john.doe.healthchain@gmail.com'
```

### Step 4: Test the Configuration

Run this command in terminal:

```bash
python manage.py shell
```

Then paste this code:

```python
from django.core.mail import send_mail
from django.conf import settings

# Test email
send_mail(
    subject='Health Chain Test Email',
    message='If you see this, Gmail SMTP is working!',
    from_email=settings.EMAIL_HOST_USER,
    recipient_list=['your-test-email@gmail.com'],  # Change this
    fail_silently=False,
)

print("✓ Email sent successfully!")
```

### Step 5: Start Using the Email Features

Now you can:
1. **Send individual emails** from beneficiary detail page
2. **Send bulk notifications** from dashboard
3. **View all sent emails** in the "Sent Emails" section

## 🔐 Security Notes

- ✅ Use **App Password**, not your regular Gmail password
- ✅ Enable **2-Factor Authentication** first
- ✅ Keep your app password secure
- ✅ Never commit `settings.py` with real credentials to Git

## ⚠️ Troubleshooting

### Error: "Invalid login or credentials"
- Check that you used the **correct App Password** (16 characters)
- Verify you enabled **2-Factor Authentication**
- Make sure **Less secure app access** is OFF (not needed with app passwords)

### Error: "Connection refused"
- Check your internet connection
- Verify Gmail SMTP port 587 is not blocked by firewall
- Try accessing https://myaccount.google.com - if it works, SMTP should work

### Error: "550-5.1.1 The email account that you tried to reach does not exist"
- Check that `EMAIL_HOST_USER` is spelled correctly
- It must be your full Gmail address

### Emails not sending but no error
- Check Django error logs
- Make sure you replaced the placeholder values in `settings.py`
- Restart Django server after changing settings

## 📱 Using Gmail with Work/Business Email

If your Gmail is part of Google Workspace (company email):
1. Contact your workspace admin for SMTP credentials
2. Use your full work email address
3. Follow similar steps but with your workspace domain

## 🔄 Alternative: Switch Back to File-Based Backend

If you want to test without actually sending emails:

```python
EMAIL_BACKEND = 'django.core.mail.backends.filebased.EmailBackend'
EMAIL_FILE_PATH = os.path.join(BASE_DIR, 'sent_emails')
```

## 📚 Additional Resources

- [Google App Passwords Help](https://support.google.com/accounts/answer/185833)
- [Gmail SMTP Settings](https://support.google.com/a/answer/176600)
- [Django Email Documentation](https://docs.djangoproject.com/en/6.0/topics/email/)
