import json
import csv
import os
import re

FILE_NAME = "contacts.json"


# -------------------------------
# Utility Functions
# -------------------------------
def load_contacts():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except:
            return []
    return []


def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


def generate_id(contacts):
    if not contacts:
        return 1
    return max(contact["id"] for contact in contacts) + 1


def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)


def validate_phone(phone):
    return phone.isdigit() and len(phone) >= 10


def print_contacts(data):
    if not data:
        print("\nNo contacts found.")
        return

    print("-" * 95)
    print(f"{'ID':<5}{'Name':<20}{'Phone':<15}{'Email':<25}{'City':<15}{'Company':<15}")
    print("-" * 95)

    for c in data:
        print(f"{c['id']:<5}{c['name']:<20}{c['phone']:<15}{c['email']:<25}{c['city']:<15}{c['company']:<15}")

    print("-" * 95)


# -------------------------------
# Core Features
# -------------------------------
def add_contact(contacts):
    print("\n--- Add Contact ---")

    name = input("Full Name: ").strip()
    phone = input("Phone Number: ").strip()
    email = input("Email Address: ").strip()
    city = input("City: ").strip()
    company = input("Company: ").strip()

    if not all([name, phone, email, city, company]):
        print("All fields are required.")
        return

    if not validate_phone(phone):
        print("Invalid phone number.")
        return

    if not validate_email(email):
        print("Invalid email address.")
        return

    contact = {
        "id": generate_id(contacts),
        "name": name,
        "phone": phone,
        "email": email,
        "city": city,
        "company": company
    }

    contacts.append(contact)
    save_contacts(contacts)
    print("Contact added successfully!")


def view_contacts(contacts):
    print("\n--- All Contacts ---")
    print_contacts(contacts)


def search_contacts(contacts):
    print("\n--- Search Contacts ---")
    keyword = input("Enter Name / Phone / Email: ").lower()

    results = [
        c for c in contacts
        if keyword in c["name"].lower()
        or keyword in c["phone"]
        or keyword in c["email"].lower()
    ]

    print_contacts(results)


def filter_contacts(contacts):
    print("\n1. Filter by City")
    print("2. Filter by Company")

    choice = input("Choose filter: ")

    if choice == "1":
        city = input("Enter city: ").lower()
        results = [c for c in contacts if city in c["city"].lower()]
        print_contacts(results)

    elif choice == "2":
        company = input("Enter company: ").lower()
        results = [c for c in contacts if company in c["company"].lower()]
        print_contacts(results)

    else:
        print("Invalid choice.")


def update_contact(contacts):
    print("\n--- Update Contact ---")
    try:
        cid = int(input("Enter Contact ID: "))
    except:
        print("Invalid ID.")
        return

    for c in contacts:
        if c["id"] == cid:
            print("Leave blank to keep old value.")

            c["name"] = input(f"Name ({c['name']}): ") or c["name"]
            c["phone"] = input(f"Phone ({c['phone']}): ") or c["phone"]
            c["email"] = input(f"Email ({c['email']}): ") or c["email"]
            c["city"] = input(f"City ({c['city']}): ") or c["city"]
            c["company"] = input(f"Company ({c['company']}): ") or c["company"]

            save_contacts(contacts)
            print("Contact updated successfully!")
            return

    print("Contact not found.")


def delete_contact(contacts):
    print("\n--- Delete Contact ---")
    keyword = input("Enter ID or Name: ").strip()

    for c in contacts:
        if keyword.isdigit() and c["id"] == int(keyword):
            contacts.remove(c)
            save_contacts(contacts)
            print("Contact deleted.")
            return

        elif keyword.lower() == c["name"].lower():
            contacts.remove(c)
            save_contacts(contacts)
            print("Contact deleted.")
            return

    print("Contact not found.")


def export_csv(contacts):
    with open("contacts.csv", "w", newline='') as file:
        writer = csv.DictWriter(file, fieldnames=["id", "name", "phone", "email", "city", "company"])
        writer.writeheader()
        writer.writerows(contacts)

    print("Contacts exported to contacts.csv")


# -------------------------------
# Main Menu
# -------------------------------
def menu():
    contacts = load_contacts()

    while True:
        print("\n===== CONTACT MANAGEMENT SYSTEM =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Filter Contacts")
        print("5. Update Contact")
        print("6. Delete Contact")
        print("7. Export to CSV")
        print("8. Exit")

        choice = input("Enter choice: ")

        try:
            if choice == "1":
                add_contact(contacts)

            elif choice == "2":
                view_contacts(contacts)

            elif choice == "3":
                search_contacts(contacts)

            elif choice == "4":
                filter_contacts(contacts)

            elif choice == "5":
                update_contact(contacts)

            elif choice == "6":
                delete_contact(contacts)

            elif choice == "7":
                export_csv(contacts)

            elif choice == "8":
                print("Goodbye!")
                break

            else:
                print("Invalid choice.")

        except Exception as e:
            print("Error:", e)


# Run Program
menu()