def check_password() -> bool:
    try:
        with open('secret/password', encoding='utf-8') as file:
            saved_password = file.read().strip()
    except FileNotFoundError as fnfe:
        print(f'Error! {fnfe}')

    if saved_password:
        password_input = input('Please enter the password: ')
        print()
        if password_input == saved_password:
            print('Correct password!\n')
            return True
    else:
        while True:
            password_input = input('Please enter a new password: ')
            print()
            if len(password_input) < 8:
                print('Password should be at least 8 characters long!\n')
            elif password_input.isalpha():
                print('Password should contain numbers or special characters!\n')
            else:
                break

        with open('secret/password', 'w', encoding='utf-8') as file:
            file.write(password_input)

        return True

def delete_password() -> None:
    with open('secret/password', 'w', encoding='utf-8') as file:
        file.write('')
    print('Password has been deleted!\n')

def change_password(new_password: str) -> None:
    with open('secret/password', 'w', encoding='utf-8') as file:
        file.write(new_password)
    print('Password has been changed!\n')