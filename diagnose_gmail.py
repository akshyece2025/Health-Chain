#!/usr/bin/env python
"""
Gmail Credentials Diagnostic Tool
Helps identify and fix Gmail authentication issues
"""

import os
import sys
import django

sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'healthchain.settings')
django.setup()

from django.conf import settings

print("=" * 70)
print("GMAIL CREDENTIALS DIAGNOSTIC")
print("=" * 70)
print()

# Check current configuration
print("📋 CURRENT CONFIGURATION:")
print(f"   Email Backend: {settings.EMAIL_BACKEND}")
print(f"   SMTP Host: {settings.EMAIL_HOST}")
print(f"   SMTP Port: {settings.EMAIL_PORT}")
print(f"   Use TLS: {settings.EMAIL_USE_TLS}")
print()

print("📧 EMAIL CONFIGURATION:")
print(f"   EMAIL_HOST_USER: {settings.EMAIL_HOST_USER}")
print(f"   EMAIL_HOST_PASSWORD: {'*' * len(settings.EMAIL_HOST_PASSWORD) if settings.EMAIL_HOST_PASSWORD else 'NOT SET'}")
print(f"   DEFAULT_FROM_EMAIL: {settings.DEFAULT_FROM_EMAIL}")
print()

# Check for placeholder values
print("🔍 CHECKING FOR ISSUES:")
print()

issues = []

if 'your-gmail' in settings.EMAIL_HOST_USER.lower():
    issues.append("❌ EMAIL_HOST_USER still has placeholder value 'your-gmail'")
else:
    print("✅ EMAIL_HOST_USER is set")

if 'your-app-password' in settings.EMAIL_HOST_PASSWORD.lower():
    issues.append("❌ EMAIL_HOST_PASSWORD still has placeholder value 'your-app-password'")
elif not settings.EMAIL_HOST_PASSWORD:
    issues.append("❌ EMAIL_HOST_PASSWORD is empty")
else:
    print("✅ EMAIL_HOST_PASSWORD is set")

if '@gmail.com' not in settings.EMAIL_HOST_USER.lower():
    issues.append("⚠️  EMAIL_HOST_USER doesn't look like a Gmail address")
else:
    print("✅ EMAIL_HOST_USER looks like a Gmail address")

if len(settings.EMAIL_HOST_PASSWORD or '') < 16:
    if settings.EMAIL_HOST_PASSWORD and 'your' not in settings.EMAIL_HOST_PASSWORD:
        issues.append("⚠️  PASSWORD is shorter than expected 16 characters (but might be OK if you used spaces)")

print()

if issues:
    print("🚨 ISSUES FOUND:")
    print()
    for issue in issues:
        print(f"   {issue}")
    print()
    print("❌ DIAGNOSIS: Your Gmail credentials are not properly configured")
    print()
    print("✅ SOLUTION:")
    print()
    print("1. Go to: https://myaccount.google.com/apppasswords")
    print("2. Create a new app password for Mail")
    print("3. Copy the 16-character password (keep the spaces!)")
    print("4. Open: healthchain/settings.py")
    print("5. Find the Email Configuration section (around line 103)")
    print("6. Update these three lines:")
    print()
    print("   EMAIL_HOST_USER = 'your-actual-gmail@gmail.com'")
    print("   EMAIL_HOST_PASSWORD = 'xxxx xxxx xxxx xxxx'  # 16 chars with spaces!")
    print("   DEFAULT_FROM_EMAIL = 'your-actual-gmail@gmail.com'")
    print()
    print("7. Save the file")
    print("8. Restart Django: python manage.py runserver")
    print()
else:
    print("✅ NO MAJOR ISSUES DETECTED")
    print()
    print("Your configuration looks correct. Testing connection...")
    print()
    
    # Try to send a test email
    from django.core.mail import get_connection
    
    try:
        connection = get_connection()
        connection.open()
        connection.close()
        print("✅ Successfully connected to Gmail SMTP!")
        print()
        print("💡 TIP: If email still won't send, try:")
        print("   1. Check that 2-Factor Authentication is ENABLED")
        print("   2. Verify app password at: https://myaccount.google.com/apppasswords")
        print("   3. Make sure you copied the ENTIRE 16-character password")
        print("   4. Restart your Django server")
        print()
    except Exception as e:
        print(f"❌ Connection test failed: {e}")
        print()
        print("This usually means:")
        print("   • Email address is wrong")
        print("   • App password is wrong or incomplete")
        print("   • 2-Factor Authentication not enabled")
        print()
        print("Fix instructions:")
        print("   1. Visit: https://myaccount.google.com")
        print("   2. Click Security")
        print("   3. Enable '2-Step Verification' if not enabled")
        print("   4. Visit: https://myaccount.google.com/apppasswords")
        print("   5. Generate a new App Password for Mail")
        print("   6. Update settings.py with the new password")
        print()

print("=" * 70)
