# Employee Directory Data Table

A Django-based employee directory component that displays employee records in a responsive table. It supports server-side search, department filtering, sorting, and pagination.

## Features

- Search employees by name, email, role, and department.
- Filter employees by department.
- Sort by name, joining date, and salary.
- Toggle ascending and descending sorting.
- Pagination with 10, 25, or 50 records per page.
- Display employee count and current page range.
- Responsive mobile layout with employee cards.
- Demo data generation using a Django management command.

## Technologies Used

- Python 3.12
- Django 5.2
- HTML5
- CSS3
- SQLite
- WhiteNoise
- Gunicorn

## Installation and Setup

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the dependencies using `pip install -r requirements.txt`.
4. Create a `.env` file with your Django environment settings.
5. Run database migrations using `python manage.py migrate`.
6. Generate demo employees using `python manage.py seed_demo`.
7. Start the development server using `python manage.py runserver`.
8. Open `http://127.0.0.1:8000/employees/` in your browser.

## Adding the Employees App to Another Django Project

1. Copy the `employees` application folder into the target Django project.
2. Add `employees` to `INSTALLED_APPS` in the target project's settings.
3. Include the employees URL configuration in the main project URL configuration.
4. Ensure the target project has the required Employee model dependencies.
5. Run migrations.
6. Start the Django server and open the employee directory URL.

## Demo Data

The `seed_demo` management command generates 300 sample employee records for testing search, filtering, sorting, and pagination.

## License

This project was created as an internship component submission.