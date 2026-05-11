notes = []
title_name = "Aayush Ko Sarangi"

def title(name):
    print(name)

def change_title():
    return input("Enter new title: ")

def create():
    notes.append(input("Note: "))

def read():
    if len(notes) == 0:
        print("No notes")
    else:
        for n in notes:
            print(n)

def update():
    old = input("Old note: ")
    new = input("New note: ")

    for i in range(len(notes)):
        if notes[i] == old:
            notes[i] = new
            return

    print("Not found")

def delete():
    note = input("Note to delete: ")

    new_list = []
    for n in notes:
        if n != note:
            new_list.append(n)

    notes.clear()
    for n in new_list:
        notes.append(n)

choice = "0"

while choice != "6":
    title(title_name)

    print("1.Add 2.View 3.Edit 4.Delete 5.Change Title 6.Exit")
    choice = input("Choice: ")

    if choice == "1":
        create()
    elif choice == "2":
        read()
    elif choice == "3":
        update()
    elif choice == "4":
        delete()
    elif choice == "5":
        title_name = change_title()
