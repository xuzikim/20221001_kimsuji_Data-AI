def load_contacts():
    contacts = {}
    try:
        with open("contacts.txt", "r", encoding="utf-8") as f:
            for line in f:
                if "," not in line:
                    continue
                name, phone = line.strip().split(",")
                contacts[name] = phone
        print("Loaded existing contacts.")

    except FileNotFoundError:
        print("No saved file found.")

    return contacts


def save_contacts(contacts):
    with open("contacts.txt", "w", encoding="utf-8") as f:
        for name, phone in contacts.items():
            f.write(f"{name},{phone}\n")


my_contacts = load_contacts()

while True:
    print("\n[MENU]  1.Add  2.View  3.Search  4.Quit")
    menu = input("Select: ")

    if menu == "1":
        name = input("name: ")
        phone = input("phonenumber: ")
        
        my_contacts[name] = phone
        print("Saved.")

    elif menu == "2":
        print("All Contacts")
        
        if not my_contacts:
            print("No contacts found.")
        else:
            for name, phone in my_contacts.items():
                print(f"Name: {name} / Phone: {phone}") 

    elif menu == "3":
        name = input("Name to search: ")
        if name in my_contacts:
            print(f"Phone number is {my_contacts[name]}.")
        else:
            print("Name is not found.")

    elif menu == "4":
        save_contacts(my_contacts)
        print("Saving to file and quitting.")
        break

    else:
        print("Invalid input.")