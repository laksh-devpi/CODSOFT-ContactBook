import json
import os

FILE_NAME = "contacts.json"


def load_contacts():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []


def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


def add_contact(contacts):
    print("\n--- Add New Contact ---")

    name = input("Enter Name: ").strip()
    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email: ").strip()
    address = input("Enter Address: ").strip()

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    })

    save_contacts(contacts)
    print("\n✅ Contact added successfully!\n")


def view_contacts(contacts):
    if not contacts:
        print("\n📭 No contacts found.\n")
        return

    print("\n========== CONTACT LIST ==========\n")

    for i, contact in enumerate(contacts, start=1):
        print(f"{i}. {contact['name']} - {contact['phone']}")

    print()


def search_contact(contacts):
    if not contacts:
        print("\n📭 No contacts found.\n")
        return

    keyword = input("\nEnter Name or Phone Number: ").strip().lower()

    found = False

    for contact in contacts:
        if keyword in contact["name"].lower() or keyword in contact["phone"]:
            print("\nContact Found")
            print("-------------------------")
            print(f"Name    : {contact['name']}")
            print(f"Phone   : {contact['phone']}")
            print(f"Email   : {contact['email']}")
            print(f"Address : {contact['address']}")
            print("-------------------------")
            found = True

    if not found:
        print("\n❌ Contact not found.\n")


def update_contact(contacts):
    if not contacts:
        print("\n📭 No contacts found.\n")
        return

    view_contacts(contacts)

    try:
        choice = int(input("Enter contact number to update: "))

        if 1 <= choice <= len(contacts):

            contact = contacts[choice - 1]

            print("\nLeave blank to keep existing value.\n")

            name = input(f"Name ({contact['name']}): ").strip()
            phone = input(f"Phone ({contact['phone']}): ").strip()
            email = input(f"Email ({contact['email']}): ").strip()
            address = input(f"Address ({contact['address']}): ").strip()

            if name:
                contact["name"] = name

            if phone:
                contact["phone"] = phone

            if email:
                contact["email"] = email

            if address:
                contact["address"] = address

            save_contacts(contacts)

            print("\n✅ Contact updated successfully!\n")

        else:
            print("\n❌ Invalid contact number.\n")

    except ValueError:
        print("\n❌ Please enter a valid number.\n")


def delete_contact(contacts):
    if not contacts:
        print("\n📭 No contacts found.\n")
        return

    view_contacts(contacts)

    try:
        choice = int(input("Enter contact number to delete: "))

        if 1 <= choice <= len(contacts):

            removed = contacts.pop(choice - 1)

            save_contacts(contacts)

            print(f"\n🗑️ {removed['name']} deleted successfully!\n")

        else:
            print("\n❌ Invalid contact number.\n")

    except ValueError:
        print("\n❌ Please enter a valid number.\n")


def main():
    contacts = load_contacts()

    while True:

        print("=" * 40)
        print("         CONTACT BOOK")
        print("=" * 40)

        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ")

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            view_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            update_contact(contacts)

        elif choice == "5":
            delete_contact(contacts)

        elif choice == "6":
            print("\n👋 Thank you for using Contact Book!")
            break

        else:
            print("\n❌ Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()