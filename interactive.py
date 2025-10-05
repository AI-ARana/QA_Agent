import pandas as pd
from src.generator import generate_test_case


def interactive_mode():
    all_cases = pd.DataFrame()
    req_id = 1

    while True:
        user_req = input("Enter a requirement (or type 'exit'): ")
        if user_req.lower() == "exit":
            break
        cases = generate_test_case(user_req, req_id)
        req_id += 1
        all_cases = pd.concat([all_cases, pd.DataFrame(cases)], ignore_index=True)
        print("\nGenerated Cases:\n", all_cases.tail(2))

    all_cases.to_csv("outputs/generated_testcases.csv", index=False)
    print("\n✅ Saved all test cases to outputs/generated_testcases.csv")


if __name__ == "__main__":
    interactive_mode()
