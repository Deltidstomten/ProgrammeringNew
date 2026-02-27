students = ["Linus", "Anton", "Olle"]
"""
print(students[1])
students.append("Johan")
print(students)
students.insert(1, "Erik")
print(students)

students.remove("Johan")
print(students)
students.pop(1)
print(students)
"""

# Används för att komma åt innehållet
for student in students:
    print(student)

numbers = [10, 77, 53, 24]

# Används för att ändra innehållet
for i in range(len(numbers)):
    numbers[i] += 10

print(numbers)




backpack = []

while True:
    print("Vad vill du göra?")
    print("1. Visa Ryggsäcken")
    print("2. Plocka upp något")
    print("3. Släppa något i ryggsäcken")
    print("4. Byta plats i ryggsäcken")
    print("q. Stänga av")

    choice = input()

    if choice == "1":
        pass
        # din kod här
    
    elif choice == "2":
        pass
        # din kod här
    elif choice == "3":
        pass
        # din kod här
    elif choice == "4":
        pass
        # din kod här
    elif choice == "q":
        break
    else:
        print("Ogiltigt Svar")
    

    input("\nTryck enter för att fortsätta...")