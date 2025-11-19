import csv
import json
from datetime import datetime

CSV_FILE = "contacts.csv"
JSON_FILE = "contacts.json"
LOG_FILE = "errors.log"


# Log error in a text file
def log_error(msg, action):
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"[{time}] {action} -> {msg}\n")


# Add a new contact
def add_contact():
    print("\n--- Add New Contact ---")
    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()

    try:
        with open(CSV_FILE, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([name, phone, email])
        print("✓ Contact saved.\n")

    except Exception as e:
        log_error(str(e), "Add Contact")
        print("✗ Could not save contact.\n")


# Display all contacts
def show_contacts():
    print("\n--- Contact List ---")

    try:
        with open(CSV_FILE, "r") as f:
            reader = list(csv.reader(f))

        if not reader:
            print("No contacts available.\n")
            return

        for name, phone, email in reader:
            print(f"Name: {name}\nPhone: {phone}\nEmail: {email}")
            print("-" * 30)

    except FileNotFoundError:
        print("No contacts saved yet.\n")


# Search contact by name
def search_contact():
    name = input("\nSearch name: ").strip().lower()

    try:
        with open(CSV_FILE, "r") as f:
            reader = csv.reader(f)

            for row in reader:
                if row and row[0].lower() == name:
                    print("\n✓ Contact Found:")
                    print(f"Name: {row[0]}\nPhone: {row[1]}\nEmail: {row[2]}\n")
                    return

        print("✗ No contact with that name.\n")

    except Exception as e:
        log_error(str(e), "Search Contact")
        print("Error while searching.\n")


# Update phone or email
def update_contact():
    name = input("\nEnter name to update: ").strip().lower()

    try:
        with open(CSV_FILE, "r") as f:
            contacts = list(csv.reader(f))

        updated = False

        for row in contacts:
            if row and row[0].lower() == name:
                print("\nWhat do you want to update?")
                print("1) Phone")
                print("2) Email")
                choice = input("Choice: ")

                if choice == "1":
                    row[1] = input("New phone: ").strip()
                elif choice == "2":
                    row[2] = input("New email: ").strip()
                else:
                    print("Invalid selection.\n")
                    return

                updated = True

        if updated:
            with open(CSV_FILE, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerows(contacts)

            print("\n✓ Contact updated.\n")
        else:
            print("✗ Contact not found.\n")

    except Exception as e:
        log_error(str(e), "Update Contact")
        print("Error in updating.\n")


# Delete contact
def delete_contact():
    name = input("\nEnter name to delete: ").strip().lower()

    try:
        with open(CSV_FILE, "r") as f:
            contacts = csv.reader(f)
            new_list = [row for row in contacts if row and row[0].lower() != name]

        deleted = len(new_list) != len(list(csv.reader(open(CSV_FILE))))

        with open(CSV_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(new_list)

        if deleted:
            print("✓ Contact removed.\n")
        else:
            print("✗ No such contact.\n")

    except Exception as e:
        log_error(str(e), "Delete Contact")
        print("Error in deleting.\n")


# Export to JSON
def save_json():
    try:
        with open(CSV_FILE, "r") as f:
            contacts = [{"name": n, "phone": p, "email": e} for n, p, e in csv.reader(f)]

        with open(JSON_FILE, "w") as f:
            json.dump(contacts, f, indent=4)

        print("\n✓ Exported to JSON.\n")

    except Exception as e:
        log_error(str(e), "Export JSON")
        print("Error exporting to JSON.\n")


# Load from JSON
def load_json():
    try:
        with open(JSON_FILE, "r") as f:
            contacts = json.load(f)

        print("\n--- Contacts From JSON ---")
        for c in contacts:
            print(f"{c['name']} | {c['phone']} | {c['email']}")
        print()

    except Exception as e:
        log_error(str(e), "Load JSON")
        print("Could not load JSON.\n")


# Main Menu
print("\n📱 Contact Management System")

while True:
    print("\n1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Export to JSON")
    print("7. Load from JSON")
    print("8. Exit")

    option = input("\nChoose an option: ")

    if option == "1":
        add_contact()
    elif option == "2":
        show_contacts()
    elif option == "3":
        search_contact()
    elif option == "4":
        update_contact()
    elif option == "5":
        delete_contact()
    elif option == "6":
        save_json()
    elif option == "7":
        load_json()
    elif option == "8":
        print("\nGoodbye!")
        break
    else:
        print("Invalid choice.\n")
