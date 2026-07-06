# 📧 Health Chain Email System Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────┐
│                   WEB INTERFACE                          │
│  Dashboard → Send Email Button → Email Composition Form  │
└───────────────────┬─────────────────────────────────────┘
                    │
                    ↓
┌─────────────────────────────────────────────────────────┐
│                  DJANGO VIEWS                            │
│  send_beneficiary_email() - Process form submission     │
│  sent_emails() - Display email history                  │
└───────────────────┬─────────────────────────────────────┘
                    │
                    ↓
┌─────────────────────────────────────────────────────────┐
│              EMAIL SENDING ENGINE                        │
│  1. Validate email address                              │
│  2. Send via Gmail SMTP                                 │
│  3. Save to database                                    │
│  4. Log status and errors                               │
└───────────────────┬─────────────────────────────────────┘
                    │
                    ↓
┌─────────────────────────────────────────────────────────┐
│              DATABASE STORAGE                            │
│  BeneficiaryEmail Model                                 │
│  - Recipient, Subject, Message                          │
│  - Sender, Timestamp, Status                            │
│  - Error messages for failed emails                     │
└─────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Configuration (settings.py)

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
DEFAULT_FROM_EMAIL = 'your-email@gmail.com'
```

### 2. Database Model (models.py)

```python
class BeneficiaryEmail(models.Model):
    beneficiary = ForeignKey(Beneficiary)
    subject = CharField()
    message = TextField()
    sent_by = ForeignKey(User)
    sent_at = DateTimeField()
    status = CharField(choices=[sent, failed, pending])
    error_message = TextField(optional)
```

### 3. Views (views.py)

#### send_beneficiary_email()
- **Route**: `/beneficiaries/<id>/send-email/`
- **Methods**: GET (show form), POST (send email)
- **Process**:
  1. Get beneficiary details
  2. Pre-fill email form with patient info
  3. Send email via send_mail()
  4. Save to BeneficiaryEmail table
  5. Redirect with success message

#### sent_emails()
- **Route**: `/emails/sent/`
- **Method**: GET with filters
- **Display**: All sent emails with pagination
- **Filters**: Status, date, patient name

### 4. Templates

#### send_email.html
- Form with subject and message fields
- Pre-filled beneficiary information
- Success/error feedback

#### sent_emails.html
- Email list with pagination
- Filters and search
- View full email in modal
- Display delivery status

### 5. Admin Interface

#### BeneficiaryEmailAdmin
- List all emails sent
- Filter by status and date
- Search by recipient or subject
- Read-only view of email details

## Data Flow

### Sending Email

```
1. User clicks "Send Email" → GET /beneficiaries/ID/send-email/
   ↓
2. Form displays with pre-filled patient details
   ↓
3. User fills subject and message → POST
   ↓
4. Django view receives form data
   ↓
5. Validate email address
   ↓
6. send_mail() sends via Gmail SMTP
   ↓
7. BeneficiaryEmail record created (status='sent')
   ↓
8. Success message shown
   ↓
9. Redirect to beneficiary detail page
```

### Viewing Emails

```
1. User goes to Dashboard → "View Sent Emails"
   ↓
2. GET /emails/sent/ 
   ↓
3. Django retrieves all BeneficiaryEmail records
   ↓
4. Apply filters (status, date, name)
   ↓
5. Paginate results (20 per page)
   ↓
6. Display in table with view modal
```

## Error Handling

### Email Sending Error
```python
try:
    send_mail(...)
except Exception as e:
    # Save failed email record
    BeneficiaryEmail.objects.create(
        status='failed',
        error_message=str(e)
    )
    # Show user message
    messages.error(request, f'Email failed: {e}')
```

### Common Errors

| Error | Cause | Solution |
|-------|-------|----------|
| SMTPAuthenticationError | Wrong credentials | Check Gmail app password |
| SMTPNotSupportedError | 2FA not enabled | Enable 2-Step Verification |
| ConnectionRefusedError | Port blocked | Check firewall settings |
| SMTPServerDisconnected | Network issue | Check internet connection |

## Features Matrix

| Feature | Individual | Bulk | Admin |
|---------|-----------|------|-------|
| Send Email | ✅ | ✅ | ✅ |
| Schedule Email | ❌ | ❌ | - |
| View History | ✅ | ✅ | ✅ |
| Filter Emails | ✅ | ✅ | ✅ |
| Resend Failed | ❌ | ❌ | - |
| Attach Files | ❌ | ❌ | - |
| HTML Emails | ✅ | ✅ | - |
| Track Opens | ❌ | ❌ | - |

## Integration Points

### 1. Beneficiary Detail Page
- Added "Send Email" button
- Links to email composition form

### 2. Dashboard
- Quick action button for "Send Notifications"
- Quick action button for "View Sent Emails"
- Email button in Recent Beneficiaries table

### 3. Admin Panel
- BeneficiaryEmailAdmin for viewing sent emails
- Filters and search functionality
- Readonly access to email details

### 4. URL Routes
```python
/beneficiaries/<id>/send-email/          # Send email form
/emails/sent/                             # Email history
/admin/core/beneficiaryemail/             # Admin panel
```

## Security Measures

1. **Login Required**: All email views require authentication
2. **User Tracking**: Records who sent each email
3. **Error Logging**: Logs all email errors
4. **Input Validation**: Validates email addresses
5. **CSRF Protection**: Form includes CSRF token
6. **App Password**: Uses Gmail App Password, not regular password

## Performance Considerations

1. **Database Indexes**: Email table indexed by status and sent_at
2. **Pagination**: 20 emails per page in history view
3. **Bulk Operations**: Queries optimized with select_related()
4. **Async Sending**: Currently synchronous (can be made async)

## Future Enhancements

- [ ] Async email sending with Celery
- [ ] Email templates and scheduling
- [ ] HTML email support
- [ ] Email attachments (certificates)
- [ ] Delivery tracking
- [ ] Retry failed emails
- [ ] Email statistics dashboard
- [ ] SMS notifications
- [ ] Email batch operations

## Testing the System

### Unit Test
```python
def test_send_beneficiary_email():
    beneficiary = Beneficiary.objects.create(...)
    response = client.post(
        f'/beneficiaries/{beneficiary.id}/send-email/',
        {
            'subject': 'Test',
            'message': 'Hello'
        }
    )
    assert BeneficiaryEmail.objects.count() == 1
```

### Manual Test
```bash
python manage.py test_gmail your@email.com
```

### Integration Test
1. Start server: `python manage.py runserver`
2. Go to: http://localhost:8000/
3. Login and navigate to beneficiary
4. Click "Send Email"
5. Fill form and submit
6. Check email was received
7. Verify in database: `python manage.py shell`
