def create_note(visibility: bool, notes_list: list[dict], *data) -> list[dict]:
    name, text = data
    notes_list.append({name: text})
    save_to_file(visibility, name, text)
    print(load_from_file())
    if visibility:
        print('Created a note successfully!\n')

    return notes_list

def show_notes(notes_list: list[dict]) -> None:
    if notes_list:
        print('All the relevant notes:')
        for dictionary in notes_list:
            for value in dictionary.values():
                print(''.join(dictionary.keys()), ' \'\'\'this note has ' + str(len(value.split())) + ' word(s)\'\'\'', sep='')
        print()
    else:
        print('There are no notes created yet!\n')

def find_note(notes_list: list[dict], name: str) -> str | None:
    for dictionary in notes_list:
        if name in dictionary:
            return dictionary[name]
    else:
        return None

def find_notes_by_word(notes_list: list[dict], word: str) -> list[dict]:
    found_notes = []
    for dictionary in notes_list:
        if word.lower() in dictionary:
            found_notes.append(dictionary)
    return found_notes

def save_to_file(visibility: bool, *data) -> None:
    name, text = data
    with open('notes.txt', 'a', encoding='utf-8') as file:
        file.write(name + ': ' + text + '\n----------\n')
    if visibility:
        print('Saved to the file successfully!\n')

def load_from_file() -> str:
    try:
        with open('notes.txt', encoding='utf-8') as file:
            print('All saved notes:')
            return file.read()
    except FileNotFoundError as fnfe:
        return f'Error! {fnfe}'

def clear_file(visibility: bool) -> list:
    with open('notes.txt', 'w', encoding='utf-8') as file:
        file.write('')

    if visibility:
        print('Cleared successfully!\n')

    return []