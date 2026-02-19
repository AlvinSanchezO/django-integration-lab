# Django Integration Lab 

This project is a laboratory practice for the **Mobile Application Development** course at **CESUN University**. The primary goal is to demonstrate the integration of a robust backend with external clients using a RESTful architecture.

## Project Description
A product management API was developed using **Django** and **Django REST Framework (DRF)**. The system allows for a complete Data Lifecycle (CRUD) and was validated through Python automation scripts and manual testing in Postman.

## Tech Stack
* **Backend:** Django 5.x + Django REST Framework.
* **Database:** SQLite (Development).
* **Client:** Python `requests` library.
* **Testing:** Postman API Platform.
* **Version Control:** Git & GitHub.

## Key Features
- **Create (POST):** New product registration with data validation.
- **Read (GET):** General list and individual product detail retrieval.
- **Update (PUT/PATCH):** Full and partial information updates.
- **Delete (DELETE):** Physical record removal with 204 response handling.
- **Error Handling:** Implementation of `try-except` blocks to manage server downtime and timeouts.

## Testing Evidence (Postman)
During development, the following HTTP status codes were validated to ensure communication integrity:
* `200 OK`: Successful read and update requests.
* `201 Created`: Successful resource creation.
* `204 No Content`: Confirmation of successful deletion.
* `404 Not Found`: Validation of non-existent resources.

## Repository Structure
* `/backend`: Contains server logic, database models, and API endpoints.
* `/client_script`: Contains the `client.py` script used for automated integration tests.

## Author
**Alvin Sánchez** *Software Development Engineering Student - CESUN* Expected Graduation: August 2026.

---
*Project developed for academic purposes.*

---
*Laboratorio realizado para fines académicos.*
