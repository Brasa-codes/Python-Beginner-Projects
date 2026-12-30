# Loan Eligibility Checker v2
def ask_yes_no(question: str) -> bool:
    while True:
        answer = input(f"{question} (y/n): ").strip().lower()
        match answer:
            case "y":
                return True
            case "n":
                return False
            case _:
                print("Invalid option, please enter 'y' or 'n'.")


def check_eligibility(high_income: bool, great_credit: bool, student: bool) -> str:
    if student:
        return "Not eligible (students are not eligible)"
    if high_income or great_credit:
        return "Eligible"
    return "Not eligible (requires high income or great credit)"

def main():
    print("=== Loan Eligibility Checker ===")
    
    is_adult = ask_yes_no("Are you 18 or older?")
    if not is_adult:
        print("Not eligible (must be 18 or older)")
        return

    high_income = ask_yes_no("Do you have high income?")
    great_credit = ask_yes_no("Do you have great credit?")
    student = ask_yes_no("Are you currently a student?")

    result = check_eligibility(high_income, great_credit, student)
    print("\nResult:", result)

main()
 
