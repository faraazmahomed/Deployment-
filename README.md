# Deployment- This is a deployment of a static website I created earlier called Shopity. 

Shopity Marketplace
Shopity is a modular, multi-vendor e-commerce platform built with Django. It supports role-based access for buyers, vendors, and administrators, and includes product management, a shopping cart, order checkout, password reset workflows, and email notifications.


Features
Multi-Vendor Store Management: Vendors can create stores, manage product catalogs, and update customer order fulfillment and tracking statuses.
Role-Based Views & Dashboards: Dedicated workflows and permissions for Buyers, Vendors, and Administrators.
Session Shopping Cart & Checkout: Session-backed cart management with order creation and email invoice delivery.
Account & Password Reset Workflows: User registration, authentication, and password reset support.
Global Context Processors: Automatic detection and template injection of vendor store status and cart state.


Project Structure
shopity_projectproper/
├── marketplace/
│   ├── management/
│   ├── templates/
│   │   └── marketplace/
│   ├── admin.py
│   ├── apps.py
│   ├── cart.py
│   ├── context_processors.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   ├── views_vendor.py
│   └── views_admin.py
├── shopity_projectproper/
│   ├── settings.py
│   └── urls.py
├── .env.example
├── .flake8
├── .gitignore
├── manage.py
├── README.md
└── requirements.txt


Prerequisites
Python 3.10+
MariaDB or MySQL Server (running locally on port 3306)
pip package manager
Git


Installation & Setup
1. Clone the Repository
Run git clone first, then enter the project directory on a separate line:

git clone https://github.com/faraazmahomed/shopity.git

cd shopity
2. Create and Activate a Virtual Environment
Windows (PowerShell):

python -m venv .venv

.venv\Scripts\Activate.ps1

macOS / Linux:

python3 -m venv .venv

source .venv/bin/activate
3. Install Dependencies
pip install -r requirements.txt
4. Configure Environment Variables (.env.example to .env)
Because .env is listed in .gitignore and excluded from version control, copy .env.example to .env and populate your local database and email credentials:

Windows (PowerShell):

Copy-Item .env.example .env

macOS / Linux:

cp .env.example .env

Open .env in your editor and configure your database variables (DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT) and email variables.
5. Configure Email Settings
Shopity uses Django's email backend for order invoices and password reset emails. Configure the email variables in your .env file:

EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.example.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@example.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=Shopity <no-reply@example.com>

For local testing without sending external emails, you can set EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend in .env so outgoing messages print directly to the terminal running runserver.
For SMTP providers such as Gmail, use an App Password rather than your regular account password, and verify EMAIL_PORT (587 for TLS or 465 for SSL) matches your provider's requirements.
6. Configure the MariaDB / MySQL Database and User
Log in to your MariaDB or MySQL shell as root:

mysql -u root -p

Run the following SQL statements one by one to create the database and user:

CREATE DATABASE shopity_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE USER 'shopity_user'@'127.0.0.1' IDENTIFIED BY 'change_me_password';

GRANT ALL PRIVILEGES ON shopity_db.* TO 'shopity_user'@'127.0.0.1';

FLUSH PRIVILEGES;

EXIT;
7. Apply Database Migrations
Run makemigrations first, then run migrate on its own line:

python manage.py makemigrations

python manage.py migrate
8. Create a Superuser (Optional)
python manage.py createsuperuser
9. Run the Development Server
python manage.py runserver

Open your browser and visit http://127.0.0.1:8000/.


Important Endpoints
Home Page: http://127.0.0.1:8000/
Product Catalog: http://127.0.0.1:8000/catalog/
Login: http://127.0.0.1:8000/login/
Register: http://127.0.0.1:8000/register/
Vendor Dashboard: http://127.0.0.1:8000/vendor/dashboard/
Buyer Dashboard: http://127.0.0.1:8000/buyer/dashboard/
Django Admin: http://127.0.0.1:8000/admin/
