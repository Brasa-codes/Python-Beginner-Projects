# Loan Eligibility Checker
high_income = True
great_credit = True
student = False

while True:
    answer = input("Are you 18 or older? (y/n): ").strip().lower()
    
    match answer:
        case "y":
            if (high_income or great_credit) and not student:
                print("Eligible")
            else:
                print("Not eligible")
            break
            
        case "n":
            print("Not eligible (must be 18 or older)")
            break
            
        case _:
            print("Invalid option, try again.")
