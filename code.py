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
    
    for phone,contact in enumerate(contacts,start=1):
        print(f"[{phone}] : {contact['phone']}")
        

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
  
 
def search_contacts(contacts):
    search = input("What you looking for ?    ").strip().lower()
    if not search:
        print("Type someone's name ..  ")
        return
    found = []
    for contact in contacts:
        if search in contact["name"].lower():
            found.append(contact)
    
    if not found:
        print("No found")
        return
    else:
        print(f"Found {len(found)} contact(s):")
        view_contacts(found)
            
        
def edit_contact(contacts):
    view_contacts(contacts)
    if not contacts:
        return []
    
    try:
        number = int(input("which Contact number you want to edit:   "))
        if number < 1:
            print('Not valid')
            return
        contact = contacts[number - 1]
    except ValueError:
        print("Please enter a number.") 
        return    
               
    except IndexError:
        print("choose the number from the list")
        return
    
    print("Press Enter to keep the current value.")
    
    new_name = input(f"please type the new name of {contact['name']:}").strip()
    if new_name:
        contact['name'] = new_name
    else:
        print("Phone not changed (digits only).")
        
    new_email = input(f"Type the new email if {contact['email']}").strip()
    if new_email:
        contact['email'] = new_email
    else:
         print("Email not changed (must contain @).")
    save_contacts(contacts)
    print("Contact updated.")
    
    
def delete_contact(contacts):
    view_contacts(contacts)
    if not contacts:
        return []
    
    try:
        contact_number = int(input('Which number you wanna delete?   '))
        if contact_number < 1:
            print('Not valid. Choose a number from the list')
            return
        contact = contacts[contact_number-1]
    except ValueError:
        print("Please type e number form the list")
        return
    except IndexError:
        print("Not valid..")
        return
    
    
    
    confirm = input(f"Are your sure you want to delete the contact {contact['name']} y/n?")
    if not confirm == 'y':
        print("canceled")
        return
    contacts.pop(contact_number-1)
    save_contacts(contacts)
    print("One contact deleted..")
    
        
    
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
        search_contacts(contacts)
    elif choice == "4":
        edit_contact(contacts)
    elif choice == "5":
        delete_contact(contacts)
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, please choose 1-6.")