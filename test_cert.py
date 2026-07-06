#!/usr/bin/env python
"""
Test certificate generation
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'healthchain.settings')
django.setup()

from core.models import Beneficiary
from core.utils import CertificateGenerator
from django.conf import settings

try:
    beneficiary = Beneficiary.objects.get(beneficiary_id='TEST-001')
    print(f'✅ Found beneficiary: {beneficiary.name}')
    print(f'   Email: {beneficiary.email}')
    print(f'   Vaccine: {beneficiary.vaccine_type}')
    
    # Check the model methods
    print(f"   Age group: {beneficiary.get_age_group()}")
    print(f"   Days until due: {beneficiary.days_until_due()}")
    
    # Generate certificate
    print("\n🔄 Generating certificate...")
    filename = CertificateGenerator.generate_certificate(beneficiary)
    if filename:
        print(f'✅ Certificate generated: {filename}')
        
        # Check if file exists
        filepath = os.path.join(settings.MEDIA_ROOT, 'certificates', filename)
        if os.path.exists(filepath):
            print(f'✅ File exists at: {filepath}')
            # Show file size
            size = os.path.getsize(filepath)
            print(f'   File size: {size} bytes')
        else:
            print(f'❌ File not found at: {filepath}')
    else:
        print(f'❌ Certificate generation failed (returned None)')
except Beneficiary.DoesNotExist:
    print('❌ Beneficiary TEST-001 not found')
except Exception as e:
    print(f'❌ Error: {type(e).__name__}: {e}')
    import traceback
    traceback.print_exc()
