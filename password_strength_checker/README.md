# Password Strength Checker

A beginner-friendly Flask web application that checks password complexity and displays a security score from 0 to 100.

## Features

- Modern responsive cybersecurity-themed UI
- HTML, CSS, and Bootstrap frontend
- Flask backend
- Password analysis based on:
  - Length
  - Uppercase letters
  - Lowercase letters
  - Numbers
  - Special characters
- Strength classification:
  - Weak
  - Medium
  - Strong
- Score out of 100
- Security improvement suggestions
- Password visibility toggle
- SQLite history containing **only score, strength, and timestamp**
- Actual passwords are never stored in the database
- Commented Python and JavaScript code

## Project Structure

```text
password_strength_checker/
│
├── app.py
├── requirements.txt
├── README.md
├── password_history.db       # Created automatically when the app runs
│
├── templates/
│   └── index.html
│
└── static/
    └── css/
        └── style.css
```

## Installation

### 1. Create and enter the project directory

```bash
cd password_strength_checker
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

## Database Privacy

The application intentionally does **not** store the submitted password.

The SQLite table contains only:

- `score`
- `strength`
- `checked_at`

This means the database cannot be used to recover the passwords that were checked.

## How the Score Works

The example scoring system combines:

- Up to 40 points for password length
- Up to 40 points for character variety
- Up to 20 bonus points for length

The final score is capped at 100.

Strength is then classified using both score and minimum length rules.

> This is an educational password-complexity checker, not a replacement for a password manager or a dedicated password-strength estimation library.

## Security Notes for Production

For a production deployment, consider:

- Disable Flask `debug=True`
- Use HTTPS
- Add CSRF protection
- Add rate limiting
- Use a stronger password-strength estimator such as zxcvbn
- Add secure headers
- Avoid logging submitted passwords
- Never transmit or store plaintext passwords unnecessarily
- Use a production WSGI server such as Gunicorn or Waitress

## License

Use and modify this project for learning and educational purposes.
