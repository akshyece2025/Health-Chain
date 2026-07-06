#!/usr/bin/env python
"""
Test report generation
"""
import os
import sys
import django
import json

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'healthchain.settings')
django.setup()

from core.models import Beneficiary, VaccinationReport
from core.utils import ReportGenerator
from django.contrib.auth.models import User
from datetime import datetime

try:
    user = User.objects.get(username='admin')
    print(f"✅ Found admin user")
    
    # Test Monthly Summary
    print("\n🔄 Testing Monthly Summary...")
    monthly_data = ReportGenerator.get_monthly_summary()
    print(f"   Data type: {type(monthly_data)}")
    print(f"   Data: {monthly_data}")
    
    if monthly_data:
        print(f"   ✅ Monthly summary generated")
        # Try to create report
        try:
            report = VaccinationReport.objects.create(
                generated_by=user,
                title="Monthly Summary - " + datetime.now().strftime('%B %Y'),
                report_type='monthly',
                summary_data=monthly_data
            )
            print(f"   ✅ Report saved: {report.report_id}")
        except Exception as e:
            print(f"   ❌ Error saving report: {e}")
    else:
        print(f"   ❌ Monthly summary returned None")
    
    # Test Vaccine Distribution
    print("\n🔄 Testing Vaccine Distribution...")
    vaccine_data = ReportGenerator.get_vaccine_distribution()
    print(f"   Data type: {type(vaccine_data)}")
    print(f"   Data: {vaccine_data}")
    
    if vaccine_data:
        print(f"   ✅ Vaccine distribution generated")
        try:
            report = VaccinationReport.objects.create(
                generated_by=user,
                title="Vaccine Distribution Report",
                report_type='vaccine',
                summary_data=vaccine_data
            )
            print(f"   ✅ Report saved: {report.report_id}")
        except Exception as e:
            print(f"   ❌ Error saving report: {e}")
    
    # Test Age Group Statistics
    print("\n🔄 Testing Age Group Statistics...")
    age_data = ReportGenerator.get_age_group_statistics()
    print(f"   Data type: {type(age_data)}")
    print(f"   Data keys: {age_data.keys() if hasattr(age_data, 'keys') else 'N/A'}")
    
    if age_data:
        print(f"   ✅ Age group statistics generated")
        try:
            report = VaccinationReport.objects.create(
                generated_by=user,
                title="Age Group Analysis Report",
                report_type='age_group',
                summary_data=age_data
            )
            print(f"   ✅ Report saved: {report.report_id}")
        except Exception as e:
            print(f"   ❌ Error saving report: {e}")
    
    # Test Due Vaccinations
    print("\n🔄 Testing Due Vaccinations...")
    due_data = ReportGenerator.get_due_vaccinations(30)
    print(f"   Data type: {type(due_data)}")
    print(f"   Data length: {len(due_data) if hasattr(due_data, '__len__') else 'N/A'}")
    
    if due_data is not None:
        print(f"   ✅ Due vaccinations retrieved")
    else:
        print(f"   ❌ Due vaccinations returned None")
    
except Exception as e:
    print(f"❌ Error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
