import json

# Read contacts from the file (notebook -> head)
def load_contacts():
    try:
        with open("contacts.json","r") as file:
                return json.load(file)
    except FileNotFoundError:
        return []
    
# Write contacts into the file (head -> notebook)

def save_contacts(contacts):
    with open("contacts.json","w") as file:
        json.dump(contacts,file)  
  
  
def view_contacts(contacts):
    if not contacts:
        print("No contacts yet..")
        return
    
    for number,contact in enumerate(contacts,start=1):
        print(f"[{number}] : {contact['number']}")
        

def add_contacts():
    name = input("Type your name:  ")
    if not name:
        print("Name can not be empty..")
        return
    while True:
        number = input("Type the number...")
        if number.isdigit():
            break
        print("Only digit")
    
    while True:
        email_address = input("Type email.... ")
        if "@" in email_address:
             break
        print("Email address i not valid...")
    
    contacts.append({"name": name, "phone": number, "email": email_address}) 
    save_contacts(contacts)  
    print(f"Added: {name}")
    
        
    

 
    
# ---- Program starts here ----
contacts = load_contacts()

while True:
    print("\n1. View contacts")
    print("2. Add contact")
    print("3. Search contact")
    print("4. Edit contact")
    print("5. Delete contact")
    print("6. Exit")

    choice = input("Choose 1-6: ")

    if choice == "1":
        view_contacts(contacts)
    elif choice == "2":
        add_contacts()
    elif choice == "3":
        print("Coming soon")
    elif choice == "4":
        print("Coming soon")
    elif choice == "5":
        print("Coming soon")
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, please choose 1-6.")