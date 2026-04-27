# 📚 Library Management System

A simple library management system built with Flask and SQLite where students can request books and admins can manage borrowings.

## Features

### Student Features
- ✅ Login with student account
- ✅ Browse available books
- ✅ Request books (max 3 active requests)
- ✅ View all requests and their status
- ✅ Track return deadline (10 days)
- ✅ See if books are overdue
- ✅ Survey-based recommendations (demo logic, no AI required)

### Admin/Librarian Features
- ✅ Login with admin account
- ✅ View pending book requests
- ✅ Approve or reject book requests
- ✅ Register approved books as borrowed
- ✅ View all active borrowings
- ✅ See countdown to deadline for each book
- ✅ Mark books as returned
- ✅ Track overdue books

## Installation

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
python app.py
```

The server will start at `http://localhost:5000`

## Default Login Credentials

### Student Account
- **Username:** student1
- **Password:** pass123

### Admin Account
- **Username:** admin
- **Password:** admin123

## Project Structure

```
library/
├── app.py                    # Main Flask application
├── models.py                 # Database models
├── requirements.txt          # Python dependencies
└── templates/
    ├── login.html            # Login page
    ├── student_dashboard.html # Student interface
    └── admin_dashboard.html   # Admin interface
```

## How It Works

### Student Workflow
1. Login with student credentials
2. View available books in the dashboard
3. Click "Request Book" to request up to 3 books
4. Track request status (Pending → Borrowed → Returned)
5. See return deadline countdown

### Admin Workflow
1. Login with admin credentials
2. View "Pending Book Requests" section
3. Approve requests to lend books (automatically sets 10-day deadline)
4. Or reject requests
5. Monitor "Active Borrowings" to see countdown timers
6. Mark books as returned when students return them

## Database

The system uses SQLite with the following tables:
- **User:** Stores student and admin accounts
- **Book:** Library's book collection
- **BookRequest:** Tracks all book requests with status and dates

Sample data is automatically created on first run including:
- 1 admin account
- 2 student accounts
- 5 sample books

## Notes

- Each student can have maximum 3 active (approved) book requests
- Return deadline is automatically set to 10 days from approval
- The system shows overdue warnings if a student doesn't return on time
- Admins can see days remaining for each book
- Recommendations are generated locally using survey answers and book categories.
