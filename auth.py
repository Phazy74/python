user_db = []

def register():

    username = input("Enter username: ")
    password = input("Enter password: ")
    phone = input("Enter phone number: ")
    email = input("Enter email address: ")

    user ={
        "username": username,
        "password": password,
        "phone": phone,
        "email": email
    }
    user_db.append(user)
    print("Registration successful!")



while True:  
     print(" Welcome to the open network \n type Register to register and Login to login")
     user_input = input("Register or login: ")

     if user_input == "register":
          register()
          print(user_db)





