

backpack = []

while True:
    print("Vad vill du göra?")
    print("1. Visa Ryggsäcken")
    print("2. Plocka upp något")
    print("3. Slänga något i ryggsäcken")
    print("4. Byta plats i ryggsäcken")
    print("q. Stänga av")

    choice = input()

    if choice == "1":
        print("Det här finns i ryggsäcken: ")
        for pos, item in enumerate(backpack):
            print(f"{pos + 1}. {item}")
    elif choice == "2":
        item = input("Vad hittade du?: ")
        backpack.append(item)
        print(f"Stoppade {item} i ryggsäcken")
    elif choice == "3":
        item = input("Vad vill du slänga?: ")
        if item in backpack:
            backpack.remove(item)
            print(f"Slängde {item}")
        else:
            print(f"Hittade ingen {item} i ryggsäcken")
    elif choice == "4":
        pass
        # din kod här
    elif choice == "q":
        break
    else:
        print("Ogiltigt Svar")
    
    input("\nTryck enter för att fortsätta...")