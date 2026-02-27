
while True:
    print("Skriv in temperaturen i celsius")

    celsius = input()

    if celsius == "quit":
        break

    celsius = int(celsius)

    fahrenheit = (celsius * 1.8) + 32

    print("Det blir", fahrenheit, "grader fahrenheit")

    