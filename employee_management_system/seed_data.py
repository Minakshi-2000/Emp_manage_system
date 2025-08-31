#!/usr/bin/env python
"""
Data Seeding Script for Employee Management System
Run this script to populate the database with sample employee data.
"""

import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employee_management_system.settings')
django.setup()

from employee.models import Employee

def seed_employees():
    """Seed the database with sample employee data"""
    
    # Sample employee data
    employees_data = [
        {
            'name': 'John Smith',
            'department': 'IT',
            'position': 'Senior Software Engineer',
            'salary': 85000.00,
            'contact': '555-0101'
        },
        {
            'name': 'Sarah Johnson',
            'department': 'HR',
            'position': 'HR Manager',
            'salary': 75000.00,
            'contact': '555-0102'
        },
        {
            'name': 'Michael Brown',
            'department': 'FIN',
            'position': 'Financial Analyst',
            'salary': 65000.00,
            'contact': '555-0103'
        },
        {
            'name': 'Emily Davis',
            'department': 'MKT',
            'position': 'Marketing Specialist',
            'salary': 60000.00,
            'contact': '555-0104'
        },
        {
            'name': 'David Wilson',
            'department': 'OPS',
            'position': 'Operations Manager',
            'salary': 80000.00,
            'contact': '555-0105'
        },
        {
            'name': 'Lisa Anderson',
            'department': 'IT',
            'position': 'Frontend Developer',
            'salary': 70000.00,
            'contact': '555-0106'
        },
        {
            'name': 'Robert Taylor',
            'department': 'SALES',
            'position': 'Sales Representative',
            'salary': 55000.00,
            'contact': '555-0107'
        },
        {
            'name': 'Jennifer Martinez',
            'department': 'HR',
            'position': 'Recruitment Specialist',
            'salary': 58000.00,
            'contact': '555-0108'
        },
        {
            'name': 'Christopher Lee',
            'department': 'FIN',
            'position': 'Accountant',
            'salary': 62000.00,
            'contact': '555-0109'
        },
        {
            'name': 'Amanda Garcia',
            'department': 'MKT',
            'position': 'Digital Marketing Manager',
            'salary': 72000.00,
            'contact': '555-0110'
        },
        {
            'name': 'James Rodriguez',
            'department': 'OPS',
            'position': 'Logistics Coordinator',
            'salary': 58000.00,
            'contact': '555-0111'
        },
        {
            'name': 'Michelle Thompson',
            'department': 'IT',
            'position': 'DevOps Engineer',
            'salary': 90000.00,
            'contact': '555-0112'
        },
        {
            'name': 'Kevin White',
            'department': 'SALES',
            'position': 'Sales Manager',
            'salary': 75000.00,
            'contact': '555-0113'
        },
        {
            'name': 'Rachel Clark',
            'department': 'HR',
            'position': 'Training Coordinator',
            'salary': 55000.00,
            'contact': '555-0114'
        },
        {
            'name': 'Daniel Lewis',
            'department': 'FIN',
            'position': 'Budget Analyst',
            'salary': 68000.00,
            'contact': '555-0115'
        }
    ]
    
    # Check if employees already exist
    existing_count = Employee.objects.count()
    if existing_count > 0:
        print(f"Database already contains {existing_count} employees.")
        response = input("Do you want to add more sample data? (y/n): ").lower().strip()
        if response != 'y':
            print("Seeding cancelled.")
            return
    
    # Create employees
    created_count = 0
    for emp_data in employees_data:
        # Check if employee with same name already exists
        if not Employee.objects.filter(name=emp_data['name']).exists():
            try:
                Employee.objects.create(**emp_data)
                created_count += 1
                print(f"✓ Created: {emp_data['name']} - {emp_data['position']}")
            except Exception as e:
                print(f"✗ Error creating {emp_data['name']}: {e}")
        else:
            print(f"- Skipped: {emp_data['name']} (already exists)")
    
    print(f"\n🎉 Seeding completed!")
    print(f"📊 Total employees in database: {Employee.objects.count()}")
    print(f"✨ New employees created: {created_count}")

def show_department_stats():
    """Display department statistics"""
    print("\n📈 Department Statistics:")
    print("-" * 40)
    
    departments = Employee.DEPARTMENT_CHOICES
    for dept_code, dept_name in departments:
        count = Employee.objects.filter(department=dept_code).count()
        print(f"{dept_name:25} | {count:2} employees")
    
    print("-" * 40)
    print(f"{'Total':25} | {Employee.objects.count():2} employees")

def main():
    """Main function"""
    print("🚀 Employee Management System - Data Seeding")
    print("=" * 50)
    
    try:
        # Seed the database
        seed_employees()
        
        # Show statistics
        show_department_stats()
        
        print("\n✅ Database seeding completed successfully!")
        print("\nYou can now:")
        print("1. Run the server: python manage.py runserver")
        print("2. Access the admin panel: http://127.0.0.1:8000/admin/")
        print("3. View the dashboard: http://127.0.0.1:8000/")
        
    except Exception as e:
        print(f"\n❌ Error during seeding: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()


