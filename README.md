# flask-email-sender
A simple Flask-based Python application that sends emails using Gmail SMTP.
Flask Email Sender Application
About the Project

This is a simple Flask-based Python web application that sends an email using Gmail SMTP. When the user opens the root URL of the application, an email is automatically sent to a predefined recipient.

This project demonstrates how to use Flask and Flask-Mail to send emails programmatically.

Technologies Used

Python

Flask

Flask-Mail

Gmail SMTP

How It Works

A Flask web server is created.

Gmail SMTP credentials are configured.

When the user visits / route, an email is sent.

After sending the email, a confirmation message is shown in the browser.

How to Run the Project

Make sure Python is installed on your system.

Install required libraries:

pip install flask flask-mail


Run the Python file:

python app.py


Open your browser and go to:

http://localhost:8000/


Email will be sent successfully.

Features

Sends email using Gmail SMTP

Uses Flask framework

Simple and beginner-friendly project

Console-based backend with web trigger.

Output:

After visiting the URL, the browser will display:

email is sent.
