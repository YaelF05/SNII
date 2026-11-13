def inputInt():
    '''
    Take an int input and return it after checking type
    '''
    while True:
        value = input("Enter an integer: ")
        try:
            number = int(value)
        except ValueError:
            print("Invalid input. Please enter an integer.")
            continue

        if isinstance(number, int):
            return number

        print("Invalid input. Please enter an integer.")


if __name__ == "__main__":
    result = inputInt()
    print(result)