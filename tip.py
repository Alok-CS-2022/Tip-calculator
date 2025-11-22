while True: 
    amount = float(input("Enter total bill amount "))
    tip = float(input("What percentage tip would you like to give "))
 
    tip_amount = (tip/100)*amount
    total_amount = amount + tip_amount
    print(f'Your total amount with tip is ${total_amount} with ${tip_amount} tip')
 
    while True:
        status = input("If you want to continue press 1 else press 0 for exit: ")
        if status == "1":
            break  # This breaks the INNER loop and goes back to the OUTER one
        elif status == "0":
            print("Program ends")
            exit() # This is okay here, but 'break' would need two breaks.
        else:
            print("Invalid number entered")
    # When the inner loop breaks, it comes here and the outer loop continues.
        
        