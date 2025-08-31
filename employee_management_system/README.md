# Employee Management System

A complete Employee Management System built with Django, featuring a modern Bootstrap-based UI and comprehensive CRUD operations.

## Features

- **Admin Authentication**: Secure Django admin login system
- **Employee CRUD Operations**: Create, Read, Update, Delete employees
- **Search & Filter**: Search by name, department, or position
- **Dashboard**: Overview with employee statistics and department distribution
- **Responsive Design**: Modern Bootstrap 5 UI with mobile-friendly layout
- **SQLite Database**: Lightweight database for development and small deployments

## Employee Fields

- **Name**: Full employee name
- **Department**: Predefined department choices (IT, HR, Finance, Marketing, Operations, Sales)
- **Position**: Job title/position
- **Salary**: Annual salary amount
- **Contact**: Phone number
- **Timestamps**: Created and updated dates

## Technology Stack

- **Backend**: Django 4.2.7
- **Database**: SQLite3
- **Frontend**: HTML5, CSS3, Bootstrap 5.3.0
- **Icons**: Bootstrap Icons
- **Python**: 3.8+

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone/Download the Project

```bash
# If using git
git clone <repository-url>
cd employee_management_system

# Or download and extract the ZIP file
cd employee_management_system
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin username, email, and password.

### Step 6: Run the Development Server

```bash
python manage.py runserver
```

The application will be available at: http://127.0.0.1:8000/

## Usage

### Accessing the System

1. **Admin Panel**: http://127.0.0.1:8000/admin/
   - Use your superuser credentials to log in
   - Manage employees directly from Django admin

2. **Main Application**: http://127.0.0.1:8000/
   - Automatically redirects to dashboard
   - Requires admin login

### Navigation

- **Dashboard**: Overview with employee statistics
- **Employees**: List all employees with search and filter
- **Add Employee**: Create new employee records
- **Edit/Delete**: Manage existing employees

### Features

#### Dashboard
- Total employee count
- Department distribution with visual charts
- Quick action buttons
- System information

#### Employee Management
- **List View**: Searchable and filterable employee table
- **Add Employee**: Form with validation and live preview
- **Edit Employee**: Modify existing employee information
- **Delete Employee**: Confirmation dialog with warnings
- **View Details**: Comprehensive employee information display

#### Search & Filter
- **Search**: Find employees by name, department, or position
- **Department Filter**: Filter by specific department
- **Position Filter**: Filter by job position
- **Clear Filters**: Reset all search criteria

## Database Seeding

### Sample Employee Data

You can add sample employees through the admin panel or use Django shell:

```python
python manage.py shell

from employee.models import Employee

# Sample employees
employees = [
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
    }
]

for emp_data in employees:
    Employee.objects.create(**emp_data)

print(f"Created {len(employees)} sample employees")
exit()
```

## Project Structure

```
employee_management_system/
├── employee_management_system/     # Main project settings
│   ├── __init__.py
│   ├── settings.py                 # Django settings
│   ├── urls.py                     # Main URL configuration
│   └── wsgi.py
├── employee/                       # Employee app
│   ├── __init__.py
│   ├── admin.py                    # Admin configuration
│   ├── models.py                   # Employee model
│   ├── views.py                    # View functions
│   ├── forms.py                    # Employee forms
│   └── urls.py                     # App URL patterns
├── templates/                      # HTML templates
│   ├── base.html                   # Base template
│   └── employee/                   # Employee templates
│       ├── dashboard.html          # Dashboard page
│       ├── employee_list.html      # Employee list
│       ├── employee_form.html      # Add/Edit form
│       ├── employee_detail.html    # Employee details
│       └── employee_confirm_delete.html # Delete confirmation
├── static/                         # Static files (CSS, JS, images)
├── manage.py                       # Django management script
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

## Customization

### Adding New Departments

Edit `employee/models.py` and add new choices to `DEPARTMENT_CHOICES`:

```python
DEPARTMENT_CHOICES = [
    ('IT', 'Information Technology'),
    ('HR', 'Human Resources'),
    ('FIN', 'Finance'),
    ('MKT', 'Marketing'),
    ('OPS', 'Operations'),
    ('SALES', 'Sales'),
    ('NEW_DEPT', 'New Department'),  # Add your new department
]
```

### Styling

- Modify `templates/base.html` for global styling changes
- Update Bootstrap classes in templates for layout modifications
- Add custom CSS in the `<style>` section of base.html

## Troubleshooting

### Common Issues

1. **Migration Errors**
   ```bash
   python manage.py makemigrations --empty employee
   python manage.py migrate
   ```

2. **Static Files Not Loading**
   - Ensure `STATICFILES_DIRS` is configured in settings.py
   - Run `python manage.py collectstatic` if needed

3. **Database Issues**
   - Delete `db.sqlite3` and run migrations again
   - Check database permissions

4. **Port Already in Use**
   ```bash
   python manage.py runserver 8001  # Use different port
   ```

### Debug Mode

For development, ensure `DEBUG = True` in `settings.py`. For production, set to `False`.

## Security Notes

- Change the `SECRET_KEY` in production
- Use environment variables for sensitive settings
- Enable HTTPS in production
- Regularly update dependencies

## Deployment

### Production Considerations

1. **Database**: Consider PostgreSQL for production
2. **Static Files**: Use a CDN or web server
3. **Environment Variables**: Store sensitive data securely
4. **HTTPS**: Enable SSL/TLS encryption
5. **Backup**: Regular database backups

### Heroku Deployment

```bash
# Install Heroku CLI
heroku create your-app-name
git push heroku main
heroku run python manage.py migrate
heroku run python manage.py createsuperuser
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For issues and questions:
- Check the troubleshooting section
- Review Django documentation
- Create an issue in the repository

---

**Happy Coding! 🚀**


