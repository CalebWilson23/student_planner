# Student Assignment Planner

## Project Overview

The Student Assignment Planner is a web application designed
to help students organize their assignments, manage deadlines,
and prioritize academic responsibilities.

The application was developed using Python and Django and
deployed using Amazon Web Services (AWS).

## Live Website

https://13.58.243.236/

## Features

- User registration, login, and logout
- Create, view, edit, and delete assignments
- Mark assignments as completed
- View completed assignments
- Search assignments by title or course
- Filter assignments by priority
- Automatic due-date alerts
- Dashboard assignment statistics
- Individual user assignment management

## Best Five Techniques

1. Dynamic Dashboard Statistics
2. Assignment Search and Filtering
3. Automatic Due-Date Alerts
4. Dynamic Priority Badges and Borders
5. Django ORM and Database Management

## Learned Techniques

Three additional techniques were learned from other teams
and implemented in the application.

1. Embedded Google Maps - ChewFinder
2. Dynamic Button Text - AutoShopper
3. Favorites Icon - ChewFinder

Learned Techniques Page:
https://13.58.243.236/learned/

## Technologies Used

- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite
- Git and GitHub
- AWS EC2
- Nginx
- Gunicorn

## Installation and Setup

1. Clone the repository:

   git clone https://github.com/CalebWilson23/student_planner.git

2. Navigate to the project directory:

   cd student_planner

3. Create a virtual environment:

   python3 -m venv venv

4. Activate the virtual environment:

   source venv/bin/activate

5. Install the required dependencies:

   pip install -r requirements.txt

6. Configure local environment variables:

   export DJANGO_SECRET_KEY="$(python3 -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')"

   export DJANGO_DEBUG=True

   export DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1

7. Apply database migrations:

   python3 manage.py migrate

8. Start the development server:

   python3 manage.py runserver

9. Open the application:

   http://127.0.0.1:8000/

## Deployment

The application is hosted on an AWS EC2 instance using
Gunicorn as the application server and Nginx as the reverse
proxy. HTTPS is used to secure communication.

## Future Improvements

- Assignment reminder notifications
- Calendar integration
- Persistent favorite resources
- Study session timer
- Improved mobile responsiveness

## Developer

Caleb Wilson

GitHub: https://github.com/CalebWilson23

## Purpose

This project was developed as an individual academic project
to demonstrate web development, database management,
user authentication, and cloud deployment skills.
