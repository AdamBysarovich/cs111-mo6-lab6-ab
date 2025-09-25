#project name: cs 111 module 6 lab 6
#author:Adam Bysarovich
#creation date: September 17th 2025
#date last updated: 

#global dictionary to store contects in
contacts = {}

""
#add_contact function will add new contact to the dictionary
""
def add_contact():
    print("\n ---Add new contact---")
    name = input ("enter contact name: ").strip()


    #check and see if the contact exist
    if name in contacts: 
        print(f'Contact{name} already exist')
        choice =input("do you want to update it? (y/n): ").lower()
        if choice == "y":
            phone = input("enter contact phone number").strip()
            contacts[name] = phone
            print("contact updated! ")
        else:
            print("contact not added")
    else: 
        phone = input("enter contact phone number: ").strip()
        contacts[name] = phone
        print('contact added')

#lookup_contact function will look up a contact by name from the dictionary
# searches for contact in the dictionary and displays information related to it


def lookup_contact():
    print('/n ---look up contact --- ')
    name = input("enter the contact name to search: ").strip()


    #check if your contact exist in dictionary
    if name in contacts:
        print(f'content found! ')
        print(f'name: {name}')
        print(f'phone: {contacts[name]}')
    else: 
        print("contact not found")
              
              
def delete_contact(): 
    print("\n ---delete contact--- ")
    name = input('enter the contact name to delete: ').strip()


    # check if contact exists before removing 
    if name in contacts:
        print(f'contact to delete: {name} - {contacts[name]}')
        confirm = input('do you want to delete this contact? (y/n):').lower()
        if confirm == 'y': 
            del contacts[name]
            print("contact deleted")



#list_contacts dunction will list all contacts in the dictionary 
#shows all key value pairs stored in the dictionary

def list_contacts():
    print("\n---list all contacts ----")


    if not contacts: 
        print("no contacts found")
    else: 
        print(f'total contacts: {len(contacts)}')
        print("-"* 30)
        #loop through all dictionary items and print each one
        for name, phone in contacts.items():
            print(f'name: {name} - {phone}')
            print("-"*30)



#display menu function to display main enu options
#shows all avalibable operations to the user


#main functionn that runs the contact book applications
#contains the main program loop and handles user input