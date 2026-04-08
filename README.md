# Fichas_v2

Fichas_v2 is a Django web application designed to manage healthcare customer records and appointments in a structured and real-world way. It is not simply a generic data-entry app; instead, it supports multi-model relationships, approval-based user access, and Brazilian-specific validation for patient data.

The application is built to support a small clinic, therapist office, or care coordination team. It stores customer identity, contact details, address, health metrics, medications, surgeries, injuries, complaints, and appointment histories. App interactions are designed to reflect actual administrative and clinical workflows rather than one-off form submissions.

## Distinctiveness and Complexity

This project meets the distinctiveness and complexity requirements because it combines several advanced application behaviors in a single system. It includes:

- A custom user model with an approval workflow that prevents new accounts from logging in until an administrator approves them.
- A custom authentication backend (`accounts.backends.ApprovedUserBackend`) that enforces approval for all non-superusers.
- Multi-table modeling for customer data: one-to-one relationships for address and health records and one-to-many relationships for medications, surgeries, injuries, complaints, and appointments.
- Brazilian localization with `BRCPFField`, `BRPostalCodeField`, and `BRStateField` alongside international phone validation using `PhoneNumberField`.
- Asynchronous item creation and deletion via AJAX in the customer detail view.
- Appointment search and filtering that uses ORM annotation and exact-name matching to support workflow efficiency.

These elements make the application more complex than a basic CRUD website because they require cross-model consistency, custom permission logic, internationalized validation, and dynamic front-end interaction.

## What’s Contained in Each File

- `README.md`: full project documentation, setup steps, and explanation of distinctiveness.
- `requirements.txt`: Python packages needed to run the application.
- `manage.py`: Django management script for running the server, migrations, and tests.
- `Fichas_v2/settings.py`: project configuration, custom authentication backend, and installed apps.
- `Fichas_v2/urls.py`: root URL routing for the records and accounts apps.
- `accounts/models.py`: custom `User` model adding `is_approved`.
- `accounts/forms.py`: registration form for user creation.
- `accounts/views.py`: registration and user-edit endpoints.
- `accounts/backends.py`: custom backend enforcing approval.
- `accounts/urls.py`: login, logout, register, and edit user routes.
- `records/models.py`: all healthcare and appointment data models.
- `records/forms.py`: Django forms for customers, appointments, medications, surgeries, injuries, health records, and complaints.
- `records/views.py`: core application logic for customer creation, editing, AJAX item handling, appointment search, and user management.
- `records/urls.py`: routes for customer management, appointments, and administration.
- `records/util.py`: shared utility functions used by record views.
- Templates under `accounts/templates` and `records/templates`: HTML pages for login, registration, customer details, appointment management, and user administration.
- Static assets under `records/static/records`: CSS and JavaScript files that support layout, modals, AJAX calls, and form interaction.

## How to Run the Application

1. Open a terminal in the project root directory.
2. Create and activate a Python virtual environment:

   ```bash
   py -m venv venv
   venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Apply database migrations:

   ```bash
   py manage.py makemigrations
   py manage.py migrate
   ```

5. (Optional) Create a superuser to manage approvals:

   ```bash
   py manage.py createsuperuser
   ```

6. Run the development server:

   ```bash
   py manage.py runserver
   ```

7. Open the browser at `http://127.0.0.1:8000/`.

## Additional Notes for Staff

- The app uses `AUTH_USER_MODEL = 'accounts.User'` with a custom approval field.
- Unapproved users can register, but they cannot log in until their account is approved.
- The accounts approval workflow is intentionally separated from standard Django authentication to demonstrate additional access control logic.
- The project includes Brazilian-specific fields for CPF, CEP, and state validation, which are not typical in a generic course project.
- The `records.views.add_item` endpoint supports both creation and updates for customer-related records via JSON payloads.
- The system retains a simplified development configuration: `DEBUG = True` and SQLite. For production, `DEBUG` should be disabled and a stronger database should be used.

## Requirements

Install these packages before running the app:

- Django
- django-localflavor
- django-phonenumber-field
- django-formtools
- phonenumbers

## Why This Project Satisfies the Requirements

This project is not only functional, but it also demonstrates design decisions aligned with real application needs. It goes beyond a submission-sized exercise by enforcing a supervised login process, modeling relational healthcare data, and using front-end interactivity to manage records. That combination supports a clear distinction from more basic projects and justifies the additional complexity required for a higher-grade evaluation.
