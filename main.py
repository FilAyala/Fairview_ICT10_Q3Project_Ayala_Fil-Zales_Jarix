from pyscript import document, display

def create(e):
    password = document.getElementById('pass').value
    username = document.getElementById('user').value
    rpassword = document.getElementById('repeatpass').value
    

    if len(username) == 0 or len(password) == 0:
        display('Please make sure you have entered your details correctly.', target='msg')

    elif len(password) < 8:
        display('Please have at least 8 characters in your password.', target='msg')

    elif not password.isdigit:
        display('Please have at least one digit and one symbol in your password.', target='msg')

    elif rpassword != password:
        display('Please double check the password you have re-entered.', target='msg')

    else:
        display('Account created successfully! You may now proceed.', target='msg')
    