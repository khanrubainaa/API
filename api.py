import requests

# API URL to get all users
users_url = "https://jsonplaceholder.typicode.com/users"

try:
    # Call the API
    response = requests.get(users_url)

    # Check status code
    print("Status Code:", response.status_code)

    if response.status_code == 200:
        users = response.json()

        print("\n===== ALL USERS =====")

        for user in users:
            print("Name:", user["name"])
            print("Email:", user["email"])
            print("--------------------")
    else:
        print("Unable to fetch users.")

    # Get city of user 1
    single_user_url = "https://jsonplaceholder.typicode.com/users/1"

    response = requests.get(single_user_url)

    if response.status_code == 200:
        user_details = response.json()
        print("\nCity of User 1:", user_details["address"]["city"])
    else:
        print("User details could not be fetched.")

    # Take user ID from input
    user_id = input("\nEnter user ID (1-10): ")

    if user_id.isdigit() and 1 <= int(user_id) <= 10:
        user_url = f"https://jsonplaceholder.typicode.com/users/{user_id}"

        response = requests.get(user_url)

        if response.status_code == 200:
            user_details = response.json()

            print("\n===== USER DETAILS =====")
            print("ID:", user_details["id"])
            print("Name:", user_details["name"])
            print("Username:", user_details["username"])
            print("Email:", user_details["email"])
            print("Phone:", user_details["phone"])
            print("City:", user_details["address"]["city"])
        else:
            print("User not found.")
    else:
        print("Please enter a valid user ID between 1 and 10.")

except requests.exceptions.ConnectionError:
    print("Connection error! Please check your internet connection.")

except requests.exceptions.RequestException as error:
    print("An error occurred:", error)
