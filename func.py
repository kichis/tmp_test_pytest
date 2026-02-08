def greet(name):
    # answer = ''
    match name:
        case None | '':
            name = 'guest'
        # case '':
            # answer = 'Hello, guest!'
        # case _:
            # answer = f'Hello, {name}!'
    return f'Hello, {name}!'

def devide(a, b):
    try:
        return a / b
        # if b == 0:
    except ZeroDivisionError as e:
        # raise e
        raise ZeroDivisionError("zero!")