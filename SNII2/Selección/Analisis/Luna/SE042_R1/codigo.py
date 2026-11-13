def inputInt():
    '''
    Take an int input and return it after checking type
    '''
    while True:
        try:
            return int(input())
        except ValueError:
            continue