# name = input("Enter your name: ")
# age = input("Enter your age: ")

# print(f"Hello, {name}! You are {age} years old.")

# db_pass= "Phazy"

# password = input("Enter your password: ")


# if password == db_pass:
#     print("Access granted.")

# elif password == "2005":
#     print("Access granted.")
# else:
#     print("Access denied.")

# MTN *312# USSD Simulation (Simple version using only if / else)

# Simple MTN *312# USSD Simulation

dial = input("Dial code: ")

if dial == "*312#":
    print("\nConnecting to MTN network...")
    print("Welcome to MTN *312#")
    print("1. Data plans")
    print("2. Voice offers")
    print("3. Roaming/Intl")
    print("4. Borrow Credit")
    print("5. Recharge")
    print("6. Gift Data")
    print("7. Video Packs")
    print("8. Chat with Zigi")
    print("9. VAS")
    print("0. Back")

    main = input("Enter option: ")

    # --- MAIN MENU ---
    if main == "1":
        print("\nBuy Data Plans")
        print("1. Daily")
        print("2. 2–3 Days")
        print("3. Weekly")
        print("4. Monthly")
        print("5. 2 Months+")
        print("6. Social Bundles")
        print("7. Broadband")
        print("8. Binge Bundles")
        print("9. Family Share")
        print("10. Hot Deals")
        print("99. Next")
        print("0. Back")
        sub = input("Enter option: ")

        if sub == "1":
            print("You selected Daily Data Plans.")
        elif sub == "2":
            print("You selected 2–3 Days Data Plans.")
        elif sub == "3":
            print("You selected Weekly Data Plans.")
        elif sub == "4":
            print("You selected Monthly Data Plans.")
        elif sub == "5":
            print("You selected 2 Months+ Data Plans.")
        elif sub == "6":
            print("You selected Social Bundles.")
        elif sub == "7":
            print("You selected Broadband.")
        elif sub == "8":
            print("You selected Binge Bundles.")
        elif sub == "9":
            print("You selected Family Share.")
        elif sub == "10":
            print("You selected Hot Deals.")
        elif sub == "99":
            print("Next page not available yet.")
        elif sub == "0":
            print("Returning to main menu...")
        else:
            print("Invalid option selected.")

    elif main == "2":
        print("\nVoice Offers")
        print("1. Get 30GB for 7500")
        print("0. Back")
        print("00. Main Menu")
        sub = input("Enter option: ")

        if sub == "1":
            print("You selected: Get 30GB for ₦7,500.")
        elif sub == "0":
            print("Returning to main menu...")
        elif sub == "00":
            print("Back to Main Menu.")
        else:
            print("Invalid option.")

    elif main == "3":
        print("\nRoaming / International")
        print("1. Travel Pass Plans")
        print("2. Data Hybrid")
        print("3. Free Incoming Roaming Calls")
        print("4. Int’l Calling Bundles")
        print("5. Roaming Balance Check")
        print("6. Premium Data Roaming")
        print("0. Back")
        sub = input("Enter option: ")

        if sub == "1":
            print("You selected Travel Pass Plans.")
        elif sub == "2":
            print("You selected Data Hybrid.")
        elif sub == "3":
            print("You selected Free Incoming Roaming Calls.")
        elif sub == "4":
            print("You selected Int’l Calling Bundles.")
        elif sub == "5":
            print("You selected Roaming Balance Check.")
        elif sub == "6":
            print("You selected Premium Data Roaming.")
        elif sub == "0":
            print("Returning to main menu...")
        else:
            print("Invalid option.")

    elif main == "4" or main == "5":
        print("\nBorrow / Recharge Menu")
        print("1. Borrow Airtime")
        print("2. Borrow Data")
        print("3. Recharge")
        print("0. Back")
        sub = input("Enter option: ")

        if sub == "1":
            print("You selected Borrow Airtime.")
        elif sub == "2":
            print("You selected Borrow Data.")
        elif sub == "3":
            print("You selected Recharge.")
        elif sub == "0":
            print("Returning to main menu...")
        else:
            print("Invalid option.")

    elif main == "6":
        print("\nGift Data")
        print("1. Transfer from Data Balance")
        print("2. Buy for a Friend")
        print("3. Request from a Friend")
        print("4. View Pending Requests")
        print("0. Back")
        print("00. Main Menu")
        sub = input("Enter option: ")

        if sub == "1":
            print("You selected Transfer from Data Balance.")
        elif sub == "2":
            print("You selected Buy for a Friend.")
        elif sub == "3":
            print("You selected Request from a Friend.")
        elif sub == "4":
            print("You selected View Pending Requests.")
        elif sub == "0":
            print("Returning to main menu...")
        elif sub == "00":
            print("Back to Main Menu.")
        else:
            print("Invalid option.")

    elif main == "7":
        print("\nVideo Streaming Packs")
        print("1. Buffet Bundle")
        print("2. Showmax Mobile")
        print("0. Back")
        sub = input("Enter option: ")

        if sub == "1":
            print("You selected Buffet Bundle.")
        elif sub == "2":
            print("You selected Showmax Mobile.")
        elif sub == "0":
            print("Returning to main menu...")
        else:
            print("Invalid option.")

    elif main == "8":
        print("\nY'ello! Need Help? Chat with Zigi on your preferred channels:")
        print("WhatsApp, Facebook Messenger, Web and Telegram.")
        print("Details via SMS.")

    elif main == "9":
        print("\nVAS Services")
        print("1. CallerFeel")
        print("2. CallerTunez")
        print("0. Back")
        sub = input("Enter option: ")

        if sub == "1":
            print("You selected CallerFeel.")
        elif sub == "2":
            print("You selected CallerTunez.")
        elif sub == "0":
            print("Returning to main menu...")
        else:
            print("Invalid option.")

    elif main == "0":
        print("Invalid section. O")

    else:
        print("Invalid option selected.")

else:
    print("Invalid USSD code. Please dial *312#")