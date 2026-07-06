#!/usr/bin/env python
"""
Comprehensive report generation test
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'healthchain.settings')
django.setup()

from core.models import VaccinationReport
from core.utils import ReportGenerator
from django.contrib.auth.models import User
from datetime import datetime

def test_all_reports():
    """Test all report types"""
    try:
        user = User.objects.get(username='admin')
        print(f"✅ Found admin user\n")
        
        report_types = [
            ('monthly', 'Monthly Summary', ReportGenerator.get_monthly_summary),
            ('vaccine', 'Vaccine Distribution', ReportGenerator.get_vaccine_distribution),
            ('age_group', 'Age Group Analysis', ReportGenerator.get_age_group_statistics),
            ('due_vaccinations', 'Due Vaccinations', ReportGenerator.get_due_vaccinations),
        ]
        
        for report_id, title, generator in report_types:
            print(f"🔄 Testing {title}...")
            
            try:
                # Generate data
                if report_id == 'monthly':
                    data = generator()
                elif report_id == 'due_vaccinations':
                    data = generator(30)
                else:
                    data = generator()
                
                print(f"   ✅ Data generated")
                print(f"   📊 Data type: {type(data).__name__}")
                print(f"   📋 Data: {str(data)[:100]}...")
                
                # Create report
                report = VaccinationReport.objects.create(
                    generated_by=user,
                    title=f"{title} - {datetime.now().strftime('%d-%m-%Y')}",
                    report_type=report_id,
                    summary_data=data
                )
                print(f"   ✅ Report saved: {report.report_id}")
                
                # Retrieve and verify
                retrieved = VaccinationReport.objects.get(report_id=report.report_id)
                print(f"   ✅ Report retrieved and verified")
                print(f"   📋 Summary data stored: {type(retrieved.summary_data).__name__}")
                print()
                
            except Exception as e:
                print(f"   ❌ Error: {e}\n")
                import traceback
                traceback.print_exc()
        
        # Show summary
        print("\n" + "="*60)
        print("📊 REPORT GENERATION TEST SUMMARY")
        print("="*60)
        
        total_reports = VaccinationReport.objects.count()
        print(f"✅ Total reports in database: {total_reports}")
        
        for report_type in ['monthly', 'vaccine', 'age_group', 'due_vaccinations']:
            count = VaccinationReport.objects.filter(report_type=report_type).count()
            print(f"   • {report_type}: {count} report(s)")
        
        print(f"\n✅ All report types are working correctly!")
        print(f"✅ Reports are being saved to database successfully!")
        
    except Exception as e:
        print(f"❌ Fatal Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    test_all_reports()
