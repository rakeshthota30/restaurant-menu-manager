# Restaurant Menu Manager

A web-based Restaurant Menu Management System developed using Python, Django, and MySQL. It helps restaurant managers manage food categories, menu items, prices, images, and availability. Customers can browse the restaurant menu and view food details.

## Features

### Admin / Restaurant Manager
- Login and logout
- Manage food categories
- Add, edit, and delete food items
- Upload food images
- Update food prices
- Manage food availability (Available / Unavailable)
- View all menu items
- Search and filter food items
- View dashboard statistics

### Customer
- View restaurant menu
- Browse food items by category
- Search food items
- View food images and descriptions
- Check food prices
- Check item availability

## Technology Stack

- Python
- Django
- MySQL
- HTML
- CSS
- JavaScript
- Bootstrap

## Architecture

Browser → Django URLs → Django Views → Django Models (ORM) → MySQL Database

The application follows Django's Model-View-Template (MVT) architecture. Django authentication is used for manager login, and passwords are securely stored using password hashing.

## Security

- Django authentication
- Password hashing
- CSRF protection
- Login-required views
- Role-based access control
- Input validation
- Database constraints
- File upload validation

## Assumptions / Limitations

- Restaurant managers are responsible for managing menu items and categories.
- Customers can view menu information but cannot modify it.
- Online food ordering is not included.
- Online payment integration is not included.
- Delivery tracking is not included.
- Multiple restaurant branches are outside the current scope.

## Local Setup

1. Clone the GitHub repository.
2. Create and activate a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Create a MySQL database named `restaurant_menu_manager`.
5. Configure MySQL database credentials in Django `settings.py`.
6. Run database migrations using `python manage.py migrate`.
7. Start the server using `python manage.py runserver`.

## Live Link

http://127.0.0.1:8000/

## GitHub Repository

https://github.com/rakeshthota30/restaurant-menu-manager.git
