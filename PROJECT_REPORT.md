# BrightCare Clinic Website

## Cover Page

- **Project title:** BrightCare Clinic Website
- **Course title and code:** [Enter course title and code]
- **School:** [Enter school name]
- **Names and matriculation numbers:** [Enter names and matriculation numbers of all group members]
- **Lecturer in charge:** [Enter lecturer's name]
- **Submission date:** 20 December, 2026

## Table of Contents

1. Introduction
2. Project Objectives
3. Tools and Technologies
4. Website Design
5. Implementation
6. PHP Form Processing
7. Screenshots
8. Testing
9. Challenges and Solutions
10. Conclusion
11. References
12. Appendices

## 1. Introduction

BrightCare Clinic is a responsive web application designed to introduce patients to a clinic and allow them to request appointments. The project provides information about the clinic, its staff and facilities, available treatments, contact details, opening hours, and location. Its appointment form collects only the information needed to initiate a booking.

## 2. Project Objectives

- Present the clinic's background, services, facilities, and contact information clearly.
- Provide usable and readable navigation across desktop and mobile devices.
- Allow prospective patients to submit appointment requests through a PHP POST form.
- Validate appointment details and show clear confirmation or error messages.
- Store valid appointment requests in an SQL database.
- Avoid collecting unnecessary sensitive medical information.

## 3. Tools and Technologies

| Tool or technology | Purpose |
|---|---|
| HTML5 | Structure the website and forms |
| CSS3 | Responsive layout, typography, colours, and accessible components |
| JavaScript | Mobile navigation and preferred-date control |
| PHP | Process the appointment form, store valid requests, and send email notifications |
| SQLite/SQL | Store submitted appointment requests |
| VS Code | Source-code editing |
| Browser developer tools | Responsive testing and interface inspection |

## 4. Website Design

The website uses a calm healthcare visual style based on navy, teal, mint, and white. Its pages share a consistent header, responsive navigation, top contact bar, page banner, and footer. The main navigation connects Home, About, Services, and the appointment request page.

### Page structure

- **Home:** Clinic introduction, service highlights, and primary actions.
- **About:** Clinic background, staff description, and facilities.
- **Services:** General practice, family health, diagnostics, and specialist care.
- **Appointment:** POST form, clinic contact information, opening hours, and location.

## 5. Implementation

### 5.1 Home Page

The home page introduces BrightCare Clinic, summarizes its care offering, and links users to the services and appointment pages.

### 5.2 About Page

The About page describes the clinic's patient-focused mission, professional team, consultation rooms, laboratory, accessibility features, and patient support.

### 5.3 Services Page

The Services page presents available treatments and departments in a readable two-column layout that becomes a single column on small screens.

### 5.4 Appointment Page

The appointment page combines the booking form with contact details and opening hours. The form asks for patient name, email address, phone number, preferred date, and service only.

## 6. PHP Form Processing

The HTML appointment form uses `method="post"` and sends data to `process_appointment.php`. PHP trims submitted values and checks for required fields. It validates:

- A patient name of suitable length.
- A valid email address.
- A phone number containing permitted digits and symbols.
- A correctly formatted date that is not in the past.
- A service from the defined list.

If validation fails, the page displays an error alert containing helpful individual messages. Submitted values remain available so users can correct them without retyping everything. If validation succeeds, the application inserts the request into the `appointments` SQLite table and shows a success confirmation. No sensitive medical symptoms or diagnoses are requested.

## 7. Screenshots

### Figure 1: Home Page

![Insert home-page screenshot](screenshots/home.png)

**Description:** [Describe the home-page screenshot and key layout features.]

### Figure 2: About Page

![Insert About-page screenshot](screenshots/about.png)

**Description:** [Describe the clinic background and facilities shown.]

### Figure 3: Services Page

![Insert services-page screenshot](screenshots/services.png)

**Description:** [Describe the listed treatments or departments.]

### Figure 4: Appointment Form

![Insert appointment-form screenshot](screenshots/appointment.png)

**Description:** [Describe the form fields and contact details.]

### Figure 5: Form Validation or Submission Result

![Insert validation or confirmation screenshot](screenshots/form-result.png)

**Description:** [Describe the validation messages or success confirmation.]

### Figure 6: Mobile View

![Insert mobile-view screenshot](screenshots/mobile.png)

**Description:** [Describe the responsive navigation and mobile layout.]

## 8. Testing

| Test performed | Expected result | Actual result |
|---|---|---|
| Open each page | Home, About, Services, and Appointment pages load correctly | [Enter result after testing] |
| Test navigation links | Every link opens the correct page | [Enter result after testing] |
| Submit an incomplete form | Required-field and validation errors appear | [Enter result after testing] |
| Enter invalid email or phone data | Helpful format errors appear | [Enter result after testing] |
| Submit a valid form | Request is saved and a success confirmation appears | [Enter result after testing] |
| View on a mobile screen | Navigation and content remain usable without overflow | [Enter result after testing] |

## 9. Challenges and Solutions

**Challenge:** Keeping the user interface consistent across four separate HTML pages.

**Solution:** One shared CSS file and matching page templates were used for a consistent visual layout.

**Challenge:** Supporting SQL storage while keeping setup simple.

**Solution:** SQLite was selected and a database/table is created automatically when the first valid form request is submitted.

**Challenge:** Preventing past or invalid appointment dates.

**Solution:** Browser date controls enforce a minimum date, while PHP performs server-side date and past-date checks.

## 10. Conclusion

The BrightCare Clinic project demonstrates a complete responsive clinic website using HTML, CSS, JavaScript, PHP, and SQL. The implementation includes all required pages and a validated POST appointment form. It also organizes the project into reusable components and applies the principles of responsive and accessible web design.

## 11. References

- PHP manual: https://www.php.net/manual/
- SQLite documentation: https://www.sqlite.org/docs.html
- MDN Web Docs, HTML and CSS: https://developer.mozilla.org/
- MDN Web Docs, HTML forms: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms
- W3Schools PHP form validation tutorial: https://www.w3schools.com/php/php_form_validation.asp

## 12. Appendices

### Appendix A: Database schema

```sql
CREATE TABLE IF NOT EXISTS appointments (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  patient_name TEXT NOT NULL,
  email TEXT NOT NULL,
  phone TEXT NOT NULL,
  preferred_date TEXT NOT NULL,
  service TEXT NOT NULL,
  created_at TEXT NOT NULL
);
```

### Appendix B: Run instructions

Install PHP with SQLite support, open the project folder in a terminal, and run:

```bash
php -S localhost:8000
```

Visit `http://localhost:8000/index.html`. The SQLite database file is created automatically in the project folder after the first valid submission.
