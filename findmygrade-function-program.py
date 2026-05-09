# Elias Mandeville
# Tuesday, 10.21.25
# This program finds a grade                    


# Function definitions
def DisplayIntro():
    print("WELCOME TO FIND MY GRADE!\n\n")


def DisplayGreeting(tempName):
    print(f"Hello {tempName}")


def GetName():
    firstName = input("Enter your first name: ")
    lastName = input("Enter your last name: ")
    return firstName, lastName


def GetAge():
    age = -1
    while age < 0:
        age = int(input("Enter age: "))
        if age < 0:
            print("Enter a positive number")
    return age


def GetGrade():
    grade = -1
    while grade < 0 or grade > 100:
        grade = float(input("Enter grade between 0 and 100: "))
        if grade < 0 or grade > 100:
            print("Invalid. Grade must be between 0 and 100.\n")
    return grade


def CalcAverage(numList):
    return sum(numList) / len(numList)


def LetterGrade(numberGrade):
    if numberGrade >= 90:
        return "A"
    elif numberGrade >= 80:
        return "B"
    elif numberGrade >= 70:
        return "C"
    elif numberGrade >= 60:
        return "D"
    else:
        return "E"


def DisplayInfo(name, letGrade, age, average):
    print(f"\nName:\t\t{name}")
    print(f"Age:\t\t{age}")
    print(f"Average:\t{average:.2f}")
    print(f"Letter Grade:\t{letGrade}")


def main():
    DisplayIntro()

    # Get name
    firstName, lastName = GetName()
    fullName = f"{firstName} {lastName}"

    DisplayGreeting(firstName)
    print()

    # Get age
    age = GetAge()

    # Prepare list for 5 grades
    grades = [0.0] * 5

    # Get 5 grades
    for i in range(len(grades)):
        grades[i] = GetGrade()

    # Calculate average
    average = CalcAverage(grades)

    # Get letter grade
    ltrGrade = LetterGrade(average)

    # Display results
    DisplayInfo(fullName, ltrGrade, age, average)

    print("\nThank you for playing!")


# Call main
main()

