#!/usr/bin/env python
"""
Quick test script to verify Gmail SMTP configuration
Run this to test if your email setup is working
"""

import os
import sys
import django

# Setup Django
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'healthchain.settings')
django.setup()

from django.core.mail import send_mail
from django.conf import settings

def test_email():
    print("=" * 60)
    print("TESTING GMAIL SMTP CONFIGURATION")
    print("=" * 60)
    print()
    
    print(f"📧 Email Backend: {settings.EMAIL_BACKEND}")
    print(f"📧 SMTP Host: {settings.EMAIL_HOST}:{settings.EMAIL_PORT}")
    print(f"📧 From Email: {settings.EMAIL_HOST_USER}")
    print()
    
    # Check if credentials are still placeholder
    if 'your-gmail' in settings.EMAIL_HOST_USER or 'your-app-password' in settings.EMAIL_HOST_PASSWORD:
        print("❌ CONFIGURATION ERROR:")
        print("   You still have placeholder credentials in settings.py")
        print("   Please update:")
        print("   - EMAIL_HOST_USER = your Gmail address")
        print("   - EMAIL_HOST_PASSWORD = your App Password")
        print()
        print("📖 See GMAIL_SETUP.md for instructions")
        return False
    
    test_recipient = input("📧 Enter email to send test message to: ").strip()
    
    if not test_recipient or '@' not in test_recipient:
        print("❌ Invalid email address!")
        return False
    
    try:
        print("\n📤 Sending test email...")
        send_mail(
            subject='Health Chain SMTP Test',
            message=f'''This is a test email from Health Chain.

If you received this email, Gmail SMTP is configured correctly!

Configuration:
- From: {settings.EMAIL_HOST_USER}
- To: {test_recipient}
- Date: {django.utils.timezone.now()}

---
Health Chain System''',
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[test_recipient],
            fail_silently=False,
        )
        
        print("✅ SUCCESS! Email sent successfully!")
        print(f"   Recipient: {test_recipient}")
        print()
        print("You can now use the Health Chain email features:")
        print("1. Send individual emails to patients")
        print("2. Send bulk notifications")
        print("3. View sent emails in the admin panel")
        
        return True
        
    except Exception as e:
        print(f"❌ ERROR: {e}")
        print()
        print("Troubleshooting:")
        print("- Verify Gmail credentials are correct")
        print("- Check 2-Factor Authentication is enabled")
        print("- Ensure App Password is 16 characters")
        print("- Check internet connection")
        print()
        print("📖 See GMAIL_SETUP.md for detailed instructions")
        return False

if __name__ == '__main__':
    success = test_email()
    sys.exit(0 if success else 1)
