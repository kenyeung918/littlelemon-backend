LITTLE LEMON - BACK-END DEVELOPER CAPSTONE
==========================================
Django + Django REST Framework API for menu and table bookings.
Database: MySQL | Auth: Djoser token authentication

SETUP
-----
1. Create the MySQL database:
      CREATE DATABASE littlelemon;
2. Create and activate a virtual environment, then install packages:
      python -m venv venv
      venv\Scripts\activate          (Windows)   |   source venv/bin/activate (Mac/Linux)
      pip install -r requirements.txt
3. Set your MySQL credentials (environment variables, see .env.example):
      DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT
   Windows (cmd):  set DB_PASSWORD=your_password
   Mac/Linux:      export DB_PASSWORD=your_password
4. Migrate and run:
      python manage.py migrate
      python manage.py createsuperuser   (optional)
      python manage.py runserver
5. Run unit tests:
      python manage.py test

HTML PAGE (static content served by Django)
-------------------------------------------
GET  http://127.0.0.1:8000/

API PATHS TO TEST (Insomnia)
----------------------------
1.  POST    http://127.0.0.1:8000/auth/users/              Register
            body (JSON): {"username":"john","password":"StrongPass123!","email":"john@example.com"}
2.  POST    http://127.0.0.1:8000/auth/token/login/        Get token
            body (JSON): {"username":"john","password":"StrongPass123!"}
3.  GET     http://127.0.0.1:8000/auth/users/me/           Current user (needs token)
4.  GET     http://127.0.0.1:8000/restaurant/menu/         List menu items (public)
5.  POST    http://127.0.0.1:8000/restaurant/menu/         Create menu item (token)
            body: {"title":"Greek Salad","price":"12.50","inventory":20}
6.  GET     http://127.0.0.1:8000/restaurant/menu/1        Single menu item
7.  PUT     http://127.0.0.1:8000/restaurant/menu/1        Update menu item (token)
8.  DELETE  http://127.0.0.1:8000/restaurant/menu/1        Delete menu item (token)
9.  GET     http://127.0.0.1:8000/restaurant/booking/tables/     List bookings (token)
10. POST    http://127.0.0.1:8000/restaurant/booking/tables/     Create booking (token)
            body: {"name":"Maria","no_of_guests":3,"booking_date":"2026-12-24T19:30:00Z"}
11. GET     http://127.0.0.1:8000/restaurant/booking/tables/1/   Single booking (token)
12. PUT     http://127.0.0.1:8000/restaurant/booking/tables/1/   Update booking (token)
13. DELETE  http://127.0.0.1:8000/restaurant/booking/tables/1/   Delete booking (token)
14. POST    http://127.0.0.1:8000/auth/token/logout/       Logout (token)

For protected routes add this header in Insomnia:
      Authorization: Token <your_token>
