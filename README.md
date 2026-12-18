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

## Unsplash API Integration
After feedback from my cohort, I decided to add some imagery to the trips page to give the user a feel of where they were going. The main challenge was generating images for trips since trips are a user by user case. The Unsplash API was used to automatically displaying relevant destination images. Rather than manually uploading images for each trip, the application retrieves them dynamically from an external API. I registered an application on the Unsplash Developer platform to obtain an Access Key. The Access Key was stored in the .env file and accessed in Python using os.getenv() and the python-dotenv library. This prevents the API credentials from being hardcoded into the application or exposed on GitHub. The Python requests library was also installed to allow the Flask application to communicate with the Unsplash API through HTTP requests.

## Deployment
The Travel Planner application is deployed online using Render, allowing users to access the website without installing or running the project locally. The application uses Neon PostgreSQL as its cloud database to store trip information and checklist items.
Neon was used to host the PostgreSQL database online which makes it possible for the application to store and retrieve data. 

After creating a project in Neon, I obtained the database connection string and configured it as an environment variable called `DATABASE_URL`.

SQLAlchemy's `create_engine()` function uses this connection string to establish a connection between the Flask application and the cloud database.

Before deploying the application, I generated a `requirements.txt` file containing the Python libraries required to run the project. Gunicorn was installed to serve the Flask application in a production environment. I also configured the .gitignore file to exclude sensitive information and unnecessary development files, including the .env file and virtual environment.

The Unsplash API integration was developed and tested locally on a separate Git branch called destination-images. Before deploying the updated application, I used the Neon SQL Editor to execute an ALTER TABLE statement, adding three new columns to the existing trips table:
- image_url
- photographer
- photographer_url

This updated the database schema without requiring the existing table to be recreated. I also added the UNSPLASH_ACCESS_KEY environment variable to Render to allow the production application to communicate with Unsplash. Once the functionality had been tested locally, I pushed the feature branch to GitHub, created a pull request and merged the changes into the main branch. The updated application was then deployed on Render.

During production testing, I discovered that trips were being created successfully, but destination images were not appearing. I used the Neon SQL Editor to investigate the issue and discovered that the image-related columns contained NULL values. With the help of ChatGPT I identified that the Unsplash Access Key had been incorrectly configured as a secret file rather than an environment variable. Since the application uses Python's os.getenv() function to retrieve the Access Key, I corrected the configuration by adding it to the Environment Variables section. After redeployment, destination images were successfully retrieved and displayed on the live website.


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

## Github link 
github.com/soubyron/Databases-assignment