#This file displays all existing loans

def view_loans(loan_list):
    if not loan_list:
        print("No loan records.")
    else:
        for loan in loan_list:
            loan.show_loan_details()
            
view_loans(loan_list)