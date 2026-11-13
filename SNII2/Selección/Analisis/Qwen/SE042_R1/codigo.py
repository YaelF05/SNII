def inputInt():
    '''
    Take an int input and return it after checking type
    '''
    while True:
        try:
            user_input = input("Please enter an integer: ")
            value = int(user_input)
            return value
        except ValueError:
            print("Invalid input. Please enter a valid integer.")