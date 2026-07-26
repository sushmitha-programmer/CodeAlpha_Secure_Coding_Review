# Secure Coding Review - Vulnerable Code Example

username = input("Enter username: ")
password = input("Enter password: ")

# Hardcoded password vulnerability
if username == "admin" and password == "admin123":
    print("Login Successful")
else:
    print("Invalid Username or Password")
