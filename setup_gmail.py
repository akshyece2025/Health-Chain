#!/usr/bin/env python
"""
Gmail Configuration Helper for Health Chain
This script helps you configure Gmail SMTP for sending emails
"""

import os
import sys

def setup_gmail():
    print("=" * 60)
    print("HEALTH CHAIN - GMAIL SMTP CONFIGURATION")
    print("=" * 60)
    print()
    
    print("📧 Before you start, make sure you:")
    print("1. Have 2-Factor Authentication enabled on your Gmail")
    print("2. Created an App Password at: https://myaccount.google.com/apppasswords")
    print("3. Have your Gmail address and 16-char app password ready")
    print()
    
    input("Press Enter to continue...")
    
    # Get Gmail credentials from user
    gmail_address = input("\n📧 Enter your Gmail address: ").strip()
    app_password = input("🔐 Enter your 16-character App Password (no spaces): ").strip()
    
    # Validate
    if not gmail_address or '@' not in gmail_address:
        print("❌ Invalid email address!")
        return False
    
    if len(app_password) < 16:
        print("❌ App password should be 16 characters!")
        return False
    
    # Find settings.py
    settings_path = os.path.join(os.path.dirname(__file__), 'healthchain', 'settings.py')
    
    if not os.path.exists(settings_path):
        print(f"❌ Could not find settings.py at {settings_path}")
        return False
    
    # Read current settings
    with open(settings_path, 'r') as f:
        content = f.read()
    
    # Replace email configuration
    old_config = """EMAIL_HOST_USER = 'your-gmail@gmail.com'  # 🔴 REPLACE with your Gmail address
EMAIL_HOST_PASSWORD = 'your-app-password'  # 🔴 REPLACE with Google App Password (not your regular password)
DEFAULT_FROM_EMAIL = 'your-gmail@gmail.com'  # 🔴 REPLACE with your Gmail address"""
    
    new_config = f"""EMAIL_HOST_USER = '{gmail_address}'
EMAIL_HOST_PASSWORD = '{app_password}'
DEFAULT_FROM_EMAIL = '{gmail_address}'"""
    
    if old_config not in content:
        print("❌ Could not find email configuration in settings.py")
        print("Please manually update the email settings in healthchain/settings.py")
        return False
    
    # Update settings
    content = content.replace(old_config, new_config)
    
    # Write back
    with open(settings_path, 'w') as f:
        f.write(content)
    
    print("\n✅ Gmail configuration updated successfully!")
    print(f"   Email: {gmail_address}")
    print("   Password: [hidden]")
    print()
    print("🧪 Testing email configuration...")
    
    # Test the configuration
    os.system('python manage.py shell << EOF\nfrom django.core.mail import send_mail\nfrom django.conf import settings\ntry:\n    result = send_mail(\n        subject="Health Chain Test Email",\n        message="If you see this, Gmail SMTP is working!",\n        from_email=settings.EMAIL_HOST_USER,\n        recipient_list=[settings.EMAIL_HOST_USER],\n        fail_silently=False,\n    )\n    print("✓ Test email sent successfully!")\nexcept Exception as e:\n    print(f"✗ Error: {e}")\nEOF')
    
    return True

if __name__ == '__main__':
    setup_gmail()
