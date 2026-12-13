# BrightCare Clinic Website

## Project description

BrightCare Clinic is a responsive four-page clinic website with a home page, About page, Services page, and appointment request form. The PHP form validates patient name, email, phone number, preferred date, and selected service. Valid requests are stored in a SQLite database.

## Requirements

- PHP 8 or newer
- PHP SQLite PDO extension enabled

## Run locally

From a terminal, open this folder and run:

```bash
php -S localhost:8000
```

Then visit `http://localhost:8000/index.html`.

## Project structure

- `index.html` - Home page
- `about.html` - Clinic background, team, and facilities
- `services.html` - Available treatments and departments
- `appointment.html` - HTML appointment form
- `process_appointment.php` - PHP POST processing, validation, and SQL storage
- `style.css` - Responsive visual design
- `main.js` - Mobile navigation and date control
- `db.php` - SQLite database connection
- `schema.sql` - Database table definition
- `clinic.sqlite` - Created automatically when the first valid form is submitted

## Form behavior

The appointment form uses `POST` and rejects missing fields, invalid email addresses or phone numbers, past dates, and unsupported services. Successful submissions receive a clear confirmation message and are inserted into the database.
