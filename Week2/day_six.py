import json
import utils


def load_contacts():
    try:
        with open("contacts.json", "r") as f:
            loaded = json.loads(f.read())
            contacts = dict()

            for name, phone in loaded.items():
                name_titled = name.title()
                if name_titled in contacts.keys():
                    contacts[name_titled] = f"{phone} {contacts[name_titled]}"
                else:
                    contacts[name_titled] = phone

            return contacts
    except FileNotFoundError:
        return dict()


def save_contacts(contacts):
    with open("contacts.json", "w") as f:
        f.write(json.dumps(contacts, indent=2))


# works
def add_contact(name, phone):
    loaded = load_contacts()
    if name in loaded:
        if not utils.ask_yes_no(f"{name} already exists. Overwrite? (y/n) : "):
            print("Cancelled")
            return

    loaded[name] = phone
    save_contacts(loaded)


# works
def search_contact(name):
    loaded = load_contacts()
    if name in loaded:
        print(loaded[name])
    else:
        print("Name Not Found")


# works
def delete_contact(name):
    loaded = load_contacts()
    if name in loaded:
        del loaded[name]
        save_contacts(loaded)
    else:
        print("Name Not Found")


# works
def get_all_contacts():
    contacts = load_contacts()
    if not contacts:
        print("No contacts yet")
        return
    for name, phone in contacts.items():
        print(f"{name:<15} : {phone}")


def main():
    while True:
        print("1 - Add")
        print("2 - Search")
        print("3 - Delete")
        print("4 - List")
        print("5 - Exit")

        user_input = utils.safe_int_input("Enter a number : ", 1, 5)

        if user_input == 1:
            name = utils.ask_non_empty("Enter the contact name : ").title()
            phone = utils.ask_non_empty("Enter the contact phone : ")
            add_contact(name, phone)

        elif user_input == 2:
            name = utils.ask_non_empty("Enter the contact name : ").title()
            search_contact(name)
        elif user_input == 3:
            name = utils.ask_non_empty("Enter the contact name : ").title()
            delete_contact(name)
        elif user_input == 4:
            get_all_contacts()

        elif user_input == 5:
            break


if __name__ == "__main__":
    main()
