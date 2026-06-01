from tools import modify_password as mp, notes_tools as nt, check_data_save as cds

def main() -> None:
    correct_password = mp.check_password()

    is_visible = True

    if correct_password:
        messages_visibility = input('Do you want to be aware of all the extra messages (Y (Yes) / N (No)?\n\n').lower()
        print()
        if messages_visibility == 'n':
            is_visible = False

        notes = cds.check_save()

        print(notes)

        while True:
            try:
                choice = int(input('Please enter a number:\n'
                                   '1. Create a new note\n'
                                   '2. Show all the notes\n'
                                   '3. Find a note\n'
                                   '4. Find notes by a word\n'
                                   '5. Clear the diary\n'
                                   '6. Change the password\n'
                                   '7. Delete the password\n'
                                   '8. Exit\n\n'))
                print()
            except ValueError as ve:
                print(f'\nError! {ve}\n')
            else:
                match choice:
                    case 1:
                        note_name = input('Please enter a name of the note: ').capitalize()
                        note_text = input('Please enter a text of the note: ')
                        print()
                        notes = nt.create_note(is_visible, notes, note_name, note_text)
                    case 2:
                        nt.show_notes(notes)
                    case 3:
                        note_name = input('Please enter the name of the note you want to search for:\n').capitalize()
                        print()
                        found_note = nt.find_note(notes, note_name)
                        if found_note:
                            print(f'Note has been found:\n{found_note}\n')
                        else:
                            print('No such a note found!\n')
                    case 4:
                        word_input = input('Please enter a word: ')
                        print()
                        found_notes = nt.find_notes_by_word(notes, word_input)
                        if found_notes:
                            print(f'All the notes with a word {word_input}:\n{found_notes}\n')
                        else:
                            print(f'There are no notes with such a name!\n')
                    case 5:
                        notes = nt.clear_file(is_visible)
                    case 6:
                        new_password_input = input('Please enter a new password: ')
                        print()
                        mp.change_password(new_password_input)
                    case 7:
                        mp.delete_password()
                    case 8:
                        print('Exiting the program...')
                        break
                    case _:
                        print(f'\'{choice}\' is an unrecognizable value!\n')
    else:
        print('Incorrect password!')

if __name__ == '__main__':
    main()