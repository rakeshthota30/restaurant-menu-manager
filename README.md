# Restaurant Menu Manager

A simple web-based Restaurant Menu Management System that allows restaurant owners or staff to manage food items, categories, prices, and menu availability.

## Features

### Admin / Restaurant Manager

- Register/login
- Add new food items
- Edit food item details
- Delete food items
- Manage food categories
- Update food item prices
- Manage food item availability (Available / Unavailable)
- View all menu items
- Search food items
- Filter menu items by category

### Customer

- View restaurant menu
- Browse food items by category
- Search for food items
- View food item details
- Check food prices
- View item availability

## Technology Stack

- Python
- Flask
- Flask-SQLAlchemy
- MySQL
- PyMySQL
- HTML
- CSS
- JavaScript
- Bootstrap

## Project Structure

```text
restaurant_menu_manager/
├── app.py
├── config.py
├── extensions.py
├── requirements.txt
├── .env
├── models/
├── routes/
├── templates/
├── static/
└── database/
```

## Local Setup

### 1. Create a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Install packages

```bash
pip install -r requirements.txt
```

### 3. Create the database

Open MySQL:

```sql
CREATE DATABASE restaurant_menu_manager;
```

The application will create its tables automatically on first run.

### 4. Create `.env`

Copy `.env.example` to `.env` and update:

```ini
SECRET_KEY=your-secret-key
DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@localhost/restaurant_menu_manager
```

### 5. Run

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

## Architecture

Browser -> Flask routes -> SQLAlchemy models -> MySQL

Authentication uses Flask sessions. Passwords are stored as secure hashes using Werkzeug.

## Security

- Password hashing
- Session-based authentication
- Role-based authorization
- Database constraints
- Input validation
- Environment variables for secrets
- Protected admin/manager routes
- Validation of food item prices and availability

## Assumptions / Limitations

- Restaurant managers are responsible for managing menu items.
- Customers can view the menu but cannot modify menu details.
- Online ordering and payment systems are not included.
- Real-time notifications are not included.
- Multiple restaurant branches are outside the current scope.
- Admin dashboard functionality can be extended in future versions.
- For production deployment, use HTTPS, a strong secret key, secure cookie settings, and a managed database.

## Deployment

The project can be deployed to a Python-compatible service such as Render. Configure the production database connection and environment variables in the hosting provider.

Example production start command:

```bash
gunicorn app:app
```

## Live Links

Add your deployed application URL here.

## GitHub Links

Add your GitHub repository URL here.
