notes={}
 
def add_note_edit(title,body):
    notes[title]=body

def view_note(title):
    if title not in notes:
        return "Notes has not found"
    else:
        print(f"view the notes with title")
        return(notes[title])
def delete_note(title):
    if title not in notes:
        print("note has not found")
    else:
        del notes[title]
        print("note has been delted succesfully")

def main():

    print("welcome to our notes")
    action= int(input("please enter your action : \n 1 for view , \n 2 for add,\n 3 for delete ,\n 4 for edit , \n 5 for exit:\n "))

    while action !=5:
        if action ==1:
            if len(notes.keys()) ==0:
                print("no notes has been taken yet")
            else:
                for keys in notes.keys():
                    print(keys)
                
                note_title = input("enter the note you want to view")
                if note_title =="exit":
                    action= int(input("please enter your action : \n 1 for view , \n 2 for add,\n 3 for delete ,\n 4 for edit , \n 5 for exit:\n "))
                else :
                    print(view_note(note_title))
            action= int(input("please enter your action : \n 1 for view , \n 2 for add,\n 3 for delete ,\n 4 for edit , \n 5 for exit:\n "))
        elif action ==2:
            add_note_title =input("enter the note title\n")
            note_body= input ("enter your body:\n")
            add_note_edit(add_note_title,note_body)
            action= int(input("please enter your action : \n 1 for view , \n 2 for add,\n 3 for delete ,\n 4 for edit , \n 5 for exit:\n "))
        elif action ==3:
            note_edit_title= input ("enter your title \n:")
            note_edit_body= input ("enter your body\n:")
            add_note_edit(note_edit_title,note_edit_body)
            action= int(input("please enter your action : \n 1 for view , \n 2 for add,\n 3 for delete ,\n 4 for edit , \n 5 for exit:\n "))
        elif action== 4:
            note_del_title = input ("enter your title\n:")
            delete_note(note_del_title)
            action= int(input("please enter your action : \n 1 for view , \n 2 for add,\n 3 for delete ,\n 4 for edit , \n 5 for exit:\n "))
        else:
            action= int(input("please enter your action : \n 1 for view , \n 2 for add,\n 3 for delete ,\n 4 for edit , \n 5 for exit:\n "))
        
    print("thank you")  
main()  