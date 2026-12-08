# ReelNote

ReelNote is a personal movie journal designed for movie lovers who want a simple way to document their movie-watching experiences. This application allows users to track movies they have watched, rate them on a scale of 1-10, and write personal reviews to capture their thoughts and impressions.

Whether it's a movie watched yesterday or years ago, ReelNote provides an organized space for users to revisit their viewing history and reflect on their experiences. ReelNote makes it easy for movie lovers to remember the movies they've watched and how they felt about them. 

# Live Deployment

You can access ReelNote here: https://reelnote.onrender.com/

**NOTE**: Since ReelNote uses Render's free hosting service, the website may take a little longer to load. Once loaded, you should be redirected to the login page. 

# Local Installation

**1. Clone the Repository**

```bash
git clone https://github.com/joe-nguyenn/ReelNote.git
```


**2. Navigate to the Project Directory**

```bash
cd ReelNote
```

**3. Install the required dependencies**

```bash
python -m pip install -r requirements.txt
```

**4. Set up the database**

```bash
python manage.py migrate
```

# Getting Started

To start ReelNote, open a terminal (make sure you are still in the project directory) and simply run:

```bash
python manage.py runserver
```

Once the server starts, open a web browser and navigate to:

http://127.0.0.1:8000/

To stop the server, press `Ctrl + C` in the terminal.

# Project Documentation

The following documentation includes the C4 diagrams, Mockup, and User/Misuser Stories

See [Project Documentation](docs/README.md) for more details.

# Testing

ReelNote includes 10 authomated Django tests covering authentication, authorization, movie management, input validation, and CSRF protection.

For detailed test results and evidence, see the [Testing Documentation](docs/testing.md)

# License

ReelNote is licensed under the MIT [LICENSE](LICENSE).

Copyright (c) Joseph B. Nguyen 2026
