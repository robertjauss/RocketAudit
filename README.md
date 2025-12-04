Rocket Audit
===================

Overview
--------

A simple admin dashboard for moderating user DMs in a Rocket.Chat instance. Such tools are normally only
available in the enterprise (i.e. paid) editions of Rocket.Chat, but this uses the RC API to give that
functionality to the masses. Definitely helps with community chats to make sure nothing against TOS
is going on in DMs.

Technologies Used
------------------

- Python
- Django
- Web Awesome
- Docker
- Docker Compose

Getting Started
---------------

- Local development
  1. Ensure Python is installed
  2. Clone the repository: `git clone <repository_url>`
  3. Navigate to the project directory and create a virtual environment: `python -m venv venv && source venv/bin/activate`
  4. Install the project's dependencies: `pip install -r requirements.txt`
  5. Start the development server: `python manage.py runserver runserver`
- Production deployment
  1. Clone repo
  2. Build docker image: `docker build -t rocket_audit .`
  3. Start container: `docker run -d rocket_audit`
  4. Point web server (NGINX, Apache, etc.) at localhost:8000

License
-------

This project is licensed under [Apache-2.0 license](LICENSE).