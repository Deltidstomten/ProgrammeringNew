
while True:
    print("Skriv in ett nummer!")

    number_1 = input()

    try:
        number_1 = int(number_1)
        break
    except ValueError:
        print("Nej! Det där var inte ett nummer!")