from tools import notes_tools as nt

def check_save() -> list[dict] | list:
    saved_notes = []
    try:
        with open('notes.txt', encoding='utf-8') as file:
            for line in file:
                if line.replace('-', '').strip():
                    key = line.strip().split(': ')[0]
                    value = line.strip().split(': ')[1]
                    saved_notes.append({key: value})
    except FileNotFoundError as fnfe:
        print(f'Error! {fnfe}')

    if saved_notes:
        print('Loaded saved notes\n')
        print(nt.load_from_file())
        return saved_notes
    else:
        return []