import os
import django
from dotenv import load_dotenv

load_dotenv()
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'healthcare_backend.settings')
django.setup()

from django.db import connection
from django.contrib.auth.models import User
from patients.models import Patient
from doctors.models import Doctor
from mappings.models import PatientDoctorMapping

def check_database():
    print("=" * 60)
    print("DATABASE CONNECTION CHECK")
    print("=" * 60)
    
    # Check database connection
    print(f"\nDatabase Engine: {connection.settings_dict['ENGINE']}")
    print(f"Database Name: {connection.settings_dict['NAME']}")
    print(f"Database Host: {connection.settings_dict['HOST']}")
    print(f"Database Port: {connection.settings_dict['PORT']}")
    print(f"Database User: {connection.settings_dict['USER']}")
    
    print("\n" + "=" * 60)
    print("CHECKING TABLES")
    print("=" * 60)
    
    try:
        with connection.cursor() as cursor:
            # Get all tables - handle both PostgreSQL and SQLite
            db_engine = connection.settings_dict['ENGINE']
            
            if 'postgresql' in db_engine:
                cursor.execute("""
                    SELECT table_name 
                    FROM information_schema.tables 
                    WHERE table_schema = 'public'
                    ORDER BY table_name;
                """)
            else:
                # SQLite fallback
                cursor.execute("""
                    SELECT name FROM sqlite_master 
                    WHERE type='table' 
                    ORDER BY name;
                """)
            
            tables = cursor.fetchall()
            
            if tables:
                print(f"\n✓ Found {len(tables)} tables in database:\n")
                for table in tables:
                    print(f"  • {table[0]}")
            else:
                print("\n✗ No tables found in database!")
                print("Run migrations: python main.py migrate")
                
    except Exception as e:
        print(f"\n✗ Error checking tables: {e}")
        print(f"Database engine: {connection.settings_dict['ENGINE']}")
        return
    
    print("\n" + "=" * 60)
    print("CHECKING DATA COUNTS")
    print("=" * 60)
    
    try:
        user_count = User.objects.count()
        patient_count = Patient.objects.count()
        doctor_count = Doctor.objects.count()
        mapping_count = PatientDoctorMapping.objects.count()
        
        print(f"\n✓ Users: {user_count}")
        print(f"✓ Patients: {patient_count}")
        print(f"✓ Doctors: {doctor_count}")
        print(f"✓ Mappings: {mapping_count}")
        
        if user_count > 0:
            print("\n" + "-" * 60)
            print("USERS IN DATABASE:")
            print("-" * 60)
            for user in User.objects.all()[:5]:
                print(f"  • {user.username} ({user.email})")
        
        if patient_count > 0:
            print("\n" + "-" * 60)
            print("PATIENTS IN DATABASE:")
            print("-" * 60)
            for patient in Patient.objects.all()[:5]:
                print(f"  • {patient.full_name} - {patient.email}")
        
        if doctor_count > 0:
            print("\n" + "-" * 60)
            print("DOCTORS IN DATABASE:")
            print("-" * 60)
            for doctor in Doctor.objects.all()[:5]:
                print(f"  • {doctor.full_name} - {doctor.get_specialization_display()}")
        
        if mapping_count > 0:
            print("\n" + "-" * 60)
            print("PATIENT-DOCTOR MAPPINGS:")
            print("-" * 60)
            for mapping in PatientDoctorMapping.objects.all()[:5]:
                print(f"  • {mapping.patient.full_name} → {mapping.doctor.full_name}")
        
    except Exception as e:
        print(f"\n✗ Error checking data: {e}")
    
    print("\n" + "=" * 60)
    print("DATABASE CHECK COMPLETE")
    print("=" * 60)


if __name__ == '__main__':
    check_database()
