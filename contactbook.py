# //contact
def contact_book_cli():
    contacts = {}
    print("\n--- Welcome to your CLI Contact Book! ---")

    def add_contact():
        name = input("Enter contact name: ").strip().title()
        if not name:
            print("Contact name cannot be empty.")
            return
        phone = input("Enter phone number: ").strip()
        email = input("Enter email address (optional): ").strip()
        address = input("Enter address (optional): ").strip()

        contacts[name] = {
            'phone': phone,
            'email': email if email else 'N/A',
            'address': address if address else 'N/A'
        }
        print(f"Contact '{name}' added successfully!")

    def view_contacts():
        if not contacts:
            print("No contacts available.")
            return
        print("\n--- Your Contacts ---")
        for name, details in sorted(contacts.items()):
            print(f"Name: {name}")
            print(f"  Phone: {details['phone']}")
            print(f"  Email: {details['email']}")
            print(f"  Address: {details['address']}")
            print("-" * 20)

    def search_contact():
        search_term = input("Enter name or phone number to search: ").strip().lower()
        found_contacts = {}
        for name, details in contacts.items():
            if search_term in name.lower() or search_term in details['phone']:
                found_contacts[name] = details

        if not found_contacts:
            print("No matching contacts found.")
            return

        print("\n--- Search Results ---")
        for name, details in found_contacts.items():
            print(f"Name: {name}")
            print(f"  Phone: {details['phone']}")
            print(f"  Email: {details['email']}")
            print(f"  Address: {details['address']}")
            print("-" * 20)

    def update_contact():
        name = input("Enter the name of the contact to update: ").strip().title()
        if name not in contacts:
            print(f"Contact '{name}' not found.")
            return

        print(f"Updating contact: {name}")
        print("Enter new details (leave blank to keep current value):")

        current_phone = contacts[name]['phone']
        new_phone = input(f"New phone number (current: {current_phone}): ").strip()
        if new_phone:
            contacts[name]['phone'] = new_phone

        current_email = contacts[name]['email']
        new_email = input(f"New email address (current: {current_email}): ").strip()
        if new_email:
            contacts[name]['email'] = new_email
        elif current_email == 'N/A' and not new_email: # Allows removing email by entering nothing
             contacts[name]['email'] = 'N/A'

        current_address = contacts[name]['address']
        new_address = input(f"New address (current: {current_address}): ").strip()
        if new_address:
            contacts[name]['address'] = new_address
        elif current_address == 'N/A' and not new_address: # Allows removing address
             contacts[name]['address'] = 'N/A'


        print(f"Contact '{name}' updated successfully!")

    def delete_contact():
        name = input("Enter the name of the contact to delete: ").strip().title()
        if name in contacts:
            confirm = input(f"Are you sure you want to delete '{name}'? (yes/no): ").strip().lower()
            if confirm == 'yes':
                del contacts[name]
                print(f"Contact '{name}' deleted.")
            else:
                print("Deletion cancelled.")
        else:
            print(f"Contact '{name}' not found.")

    while True:
        print("\n--- Contact Book Menu ---")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()
        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            update_contact()
        elif choice == '5':
            delete_contact()
        elif choice == '6':
            print("Thank you for using the Contact Book!")
            break
        else:
            print("Invalid choice. Please try again.")
    print("--------------------------------------\n")







contact_book_cli()
