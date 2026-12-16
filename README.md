# Travel Planner

## Project Overview

Travel Planner is a web application built using Flask, Python, SQLAlchemy and PostgreSQL. It allows users to organise their trips, manage travel details and create checklists for each trip. The target audience is mainly for people who have a passion for travel. However, it is user friendly for all users.

The application uses a relational database to store trip information and associated checklist items.

## Features

- Create trips: Add a destination, departure date, return date and travel status.
- View trips: Display all saved trips and their details.
- Edit trips: Update existing trip information.
- Delete trips: Remove trips and their associated checklist items.
- Manage checklists: Add, complete and delete checklist items for individual trips.
- Form validation: Prevent empty required fields and invalid travel dates.
- Responsive design: Use the application on desktop and mobile devices.

## Technologies Used

- Python 
- Flask
- HTML
- CSS
- Jinja2
- SQLAlchemy
- PostgreSQL
- Neon
- Render

## Database Structure
The application uses two related database tables.

### Trips
Stores the information for each trip.

| Column | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| destination | String(100) | Trip destination |
| departure_date | Date | Departure date |
| return_date | Date | Return date |
| travel_status | String(20) | Current trip status |

### Checklist Items

Stores the checklist tasks associated with each trip.

| Column | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| item_name | String(100) | Checklist task |
| completed | Boolean | Whether the task is completed |
| trip_id | Integer | Foreign key referencing a trip |

### Database Relationship
The `Trip` and `ChecklistItem` models have a one-to-many relationship. One trip can contain multiple checklist items, but each checklist item belongs to one trip. The `trip_id` foreign key connects checklist items to their corresponding trips.

## AI Support
During the development of this project, I used ChatGPT as a tool for mostly debiugging. AI helped me identify and resolve terminal errors, flask, SQLAlchemy and also database connections. I encountered some errors where I could not deploy my site on render and AI was an effective tool to use.

AI Assistance was also used to investigate a DetachedInstanceError, which occurred when attempting to access related checklist items after the SQLAlchemy session had closed. This was resolved by ensuring the required database operations and template rendering occurred within the active session.

AI was mainly useful in my deployment as I encountered many issues.
Specific issues included:

- Resolving a missing psycopg PostgreSQL driver dependency.
- Identifying why Gunicorn was unavailable in the Render environment.
- Updating requirements.txt to include the necessary dependencies.
- Understanding how the DATABASE_URL environment variable connects the deployed Flask application to Neon PostgreSQL.
- Understanding the difference between the local PostgreSQL database and the cloud-hosted database.

## How to Run Locally

1. Clone the GitHub repository.
2. Open the project folder in VS Code.
3. Create and activate a Python virtual environment.
4. Install the dependencies using `pip install -r requirements.txt`.
5. Create a PostgreSQL database.
6. Set the `DATABASE_URL` environment variable in a local `.env` file.
7. Run the Flask application using `python app.py`.
8. Open the local address displayed in the terminal.


## Deployment
The Travel Planner application is deployed online using Render, allowing users to access the website without installing or running the project locally. The application uses Neon PostgreSQL as its cloud database to store trip information and checklist items.

### Live Website
The deployed application can be accessed using the following link: https://databases-assignment-y287.onrender.com
Users can open the link in a web browser to access the Travel Planner application.

### How to Use the Website
1. Open the live website using the link above.
2. Select "Plan a Trip" to create a new trip.
3. Enter the destination, departure date, return date and travel status.
4. Click the submit button to save the trip.
5. Navigate to "My Trips" to view all saved trips.
6. Select a trip to view its details, edit its information or manage its checklist.
7. Add checklist items, mark them as completed or delete them when necessary.
8. Delete a trip when it is no longer needed.

### Hosting and Database Connection
The application uses the following services:

- GitHub
- Render 
- Neon

The database connection is configured using the `DATABASE_URL` environment variable. When a user creates or updates a trip on the live website, Flask processes the request and SQLAlchemy communicates with the Neon PostgreSQL database to save the changes.
The saved information can then be retrieved and displayed whenever the user visits the application.

### Deployment Configuration
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app

These commands install the required Python packages and start the Flask application on Render.

