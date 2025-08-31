# 🚀 Quick Start Guide

Get your Employee Management System up and running in minutes!

## ⚡ Quick Setup (5 minutes)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Setup Database
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Admin User
```bash
python manage.py createsuperuser
# Follow the prompts to create username/password
```

### 4. Run the Server
```bash
python manage.py runserver
```

### 5. Access Your Application
- **Main App**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## 🌱 Add Sample Data (Optional)

```bash
python seed_data.py
```

This will add 15 sample employees across different departments.

## 🎯 What You'll See

### Dashboard
- Total employee count
- Department distribution charts
- Quick action buttons

### Employee Management
- **List View**: All employees with search/filter
- **Add Employee**: Form with live preview
- **Edit/Delete**: Full CRUD operations
- **Search**: Find employees by name, department, position

### Features
- ✅ Responsive Bootstrap 5 UI
- ✅ Search and filter functionality
- ✅ Form validation
- ✅ Admin authentication
- ✅ SQLite database
- ✅ Mobile-friendly design

## 🔧 Troubleshooting

### Port Already in Use
```bash
python manage.py runserver 8001
```

### Database Issues
```bash
# Reset database
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

### Static Files Not Loading
- Check that `STATICFILES_DIRS` is set in settings.py
- Ensure templates directory exists

## 📱 Test the System

1. **Login**: Use your superuser credentials
2. **Add Employee**: Try adding a new employee
3. **Search**: Test the search functionality
4. **Edit**: Modify an existing employee
5. **Delete**: Test the delete confirmation

## 🎨 Customization

- **Colors**: Edit CSS in `templates/base.html`
- **Departments**: Add new choices in `employee/models.py`
- **Fields**: Extend the Employee model as needed

---

**Need Help?** Check the full README.md for detailed instructions!


