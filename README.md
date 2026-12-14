\# Level 4 - User Authentication Web Application



\## Project Description

This project is a User Authentication Web Application developed using Python and FastAPI. It allows users to register, log in securely, and access their own private data.



\## Technologies Used

\- Python

\- FastAPI

\- SQLite

\- SQLAlchemy

\- JWT Authentication

\- Passlib and Bcrypt

\- HTML and CSS (if added in the frontend)



\## Features

1\. User Registration

2\. Secure Password Hashing

3\. User Login

4\. JWT Token Authentication

5\. User-Specific Data Storage

6\. Private Data Access

7\. Database Integration



\## Project Files

\- `main.py` - Main FastAPI application

\- `auth.py` - Password hashing and JWT token generation

\- `database.py` - Database connection

\- `models.py` - Database models

\- `requirements.txt` - Required Python packages

\- `.gitignore` - Files excluded from Git



\## Installation and Setup



1\. Clone or download this repository.

2\. Open the project folder.

3\. Create a virtual environment:



&#x20;  `python -m venv venv`



4\. Activate the virtual environment:



&#x20;  `venv\\Scripts\\activate`



5\. Install dependencies:



&#x20;  `python -m pip install -r requirements.txt`



6\. Run the application:



&#x20;  `python -m uvicorn main:app --reload`



\## API Documentation



Open the following URL in your browser after starting the application:



`http://127.0.0.1:8000/docs`



\## Testing

The application was tested using FastAPI Swagger UI. User registration, login, JWT authentication, data creation, and user-specific data isolation were verified.



\## Conclusion

This project demonstrates secure user authentication, password hashing, JWT-based authorization, and private user data management using FastAPI and SQLite.

