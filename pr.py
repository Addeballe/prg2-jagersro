def two_letter_check():
    while True:
        namn = input("Skriv ett namn på minst två bokstäver!")
        if len(namn) > 2:
            return namn.capitalize()
        print("Du skrev inte minst två bokstäver!")
print(two_letter_check())