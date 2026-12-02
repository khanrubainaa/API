# Python API Practice

## About the Project
This project demonstrates how to connect to a real public API using Python and the requests library.

## API Used
JSONPlaceholder: https://jsonplaceholder.typicode.com/users

## Concepts Used
- `requests.get()` – Sends a GET request to the API.
- `status_code` – Checks the response status.
- `.json()` – Converts the API response into Python data.
- `try-except` – Handles connection and request errors.
- User input – Fetches details using a specific user ID.

## Features
1. Fetches and displays all users' names and email addresses.
2. Checks the API status code before processing the response.
3. Displays the city of user 1.
4. Accepts a user ID and displays the selected user's details.
5. Displays a proper message if the requested user does not exist.
6. Handles connection errors using exception handling.

## How to Run
Install the requests library:

```bash
python -m pip install requests
```

Run the program:

```bash
python api_practice.py
```

## Conclusion
This project provides practical experience in working with APIs using Python. It demonstrates how to send requests, receive JSON responses, retrieve specific information, and handle errors while communicating with an external service.