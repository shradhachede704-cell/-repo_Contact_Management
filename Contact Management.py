import json
import os

# Define the filename where contacts will be stored
DATA_FILE = "contacts.json"

def load_contacts():
    """Safely loads contacts from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return {}
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, ValueError):
        # If file is empty or corrupted, return a clean dictionary
        return {}

def save_contacts(contacts):
    """Safely writes contacts to the JSON file using json.dump."""
    try:
        with open(DATA_FILE, "w") as file:
            json.dump(contacts, file, indent=4)
        print("\n✅ Contacts saved successfully!")
    except Exception as e:
        print(f"\n❌ Error saving data to file: {e}")

def add_contact(contacts):
    """Adds a new contact profile to the database."""
    print("\n--- Add New Contact ---")
    name = input("Enter Contact Name: ").strip()
    
    if not name:
        print("❌ Error: Name cannot be blank!")
        return

    # Case-insensitive duplicate check
    if name.lower() in [key.lower() for key in contacts.keys()]:
        print(f"⚠️ Warning: A contact named '{name}' already exists.")
        return

    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email Address: ").strip()

    # Store entry details
    contacts[name] = {
        "phone": phone if phone else "N/A",
        "email": email if email else "N/A"
    }
    
    # Save to file right away
    save_contacts(contacts)

def search_contact(contacts):
    """Searches through contacts with partial name matches."""
    print("\n--- Search Contacts ---")
    query = input("Enter name search keyword: ").strip().lower()

    if not query:
        print("❌ Error: Search term cannot be empty!")
        return

    match_found = False
    print("\n--- Search Results ---")
    for name, details in contacts.items():
        if query in name.lower():
            print(f"👤 Name: {name}")
            print(f"   📞 Phone: {details.get('phone')}")
            print(f"   📧 Email: {details.get('email')}")
            print("-" * 30)
            match_found = True

    if not match_found:
        print("🔍 No matches found for that name.")

def display_all_contacts(contacts):
    """Displays every contact entry saved in the dictionary."""
    print("\n--- All Stored Contacts ---")
    if not contacts:
        print("📁 Your contact file is currently empty.")
        return

    for name, details in contacts.items():
        print(f"👤 Name: {name}")
        print(f"   📞 Phone: {details.get('phone')}")
        print(f"   📧 Email: {details.get('email')}")
        print("-" * 30)

def main():
    """Main execution loop for CLI Menu."""
    contacts = load_contacts()

    while True:
        print("\n==============================")
        print("  CONTACT MANAGEMENT CLI TOOL ")
        print("==============================")
        print("1. Add New Contact")
        print("2. Search Contact")
        print("3. View All Contacts")
        print("4. Exit")
        print("==============================")
        
        choice = input("Select an option (1-4): ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contact(contacts)
        elif choice == "3":
            display_all_contacts(contacts)
        elif choice == "4":
            print("\n👋 System closed. Happy coding!")
            break
        else:
            print("❌ Invalid input! Please choose numbers 1, 2, 3, or 4.")

if __name__ == "main":
    main()
