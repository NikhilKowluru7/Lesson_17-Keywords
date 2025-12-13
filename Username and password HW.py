MAX_ATTEMPTS = 3
attempts = 0

correct_username = "admin"
correct_password = "1234"

print(" Welcome to the Login System")

while True:
    username = input("Username: ")
    password = input("Password: ")

    
    if username == "" or password == "":
        print("username and password field can't be empty")
        continue   

    attempts += 1

    
    if attempts == 2:
        pass   

  
    if username == correct_username and password == correct_password:
        print("Correct username and password")
        break   

    else:
        print("Incorrect username or password")

    
    if attempts >= MAX_ATTEMPTS:
        print("🚫 Too many attempts")
        break   
