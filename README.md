## Threat Intelligence Platform

This project is a simple web application built with Flask and SQLite that helps manage and search threat intelligence data. It allows you to add Indicators of Compromise (IOCs) such as IP addresses, domains, or file hashes, and then search or view them later in a clean dashboard.

## Features
- Add new IOCs with type, source, and description
- View all stored threats in a dashboard
- Search for IOCs quickly using keywords
- Lightweight and easy to run locally
- Uses SQLite for storage and Flask for the web interface

## Tech Stack
- Python (Flask)
- SQLite (Database)
- HTML with Jinja templates
- Chart.js for simple visualizations

## Project Structure
threat-intel-platform/
│── app.py              # Main application
│── requirements.txt    # Python dependencies
│── static/             # Static files like JS
│── templates/          # HTML templates
│── .gitignore          # Ignore files like .db
│── README.md           # Project documentation

## Installation and Usage

1. Clone the repository:

   git clone https://github.com/aswath00/threat-intel-platform.git
   cd threat-intel-platform

2. Install dependencies:

    pip install -r requirements.txt

3. Run the application:

    python app.py

4. Open your browser at:

    http://127.0.0.1:5000/

## Notes
- The SOLite database (threat_data.db) will be created automatically when you run the app.
- By default, the app runs in debug mode for local testing.

## Demo
Here’s a quick look at the platform in action:
### Dashboard View
This is how the IOC dashboard looks with stored threats:

![Dashboard Screenshot](static/threat_intel_UI_1.png)

### Adding data
Adding IOC input to the database:

![Input Screenshot](static/threat_intel_UI_2.png)
### Search Feature
This is how the IOC dashboard looks with stored threats:

![Search Screenshot](static/threat_intel_UI_1.png)
