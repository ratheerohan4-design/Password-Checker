#Password Checker
"""One mistake that I couldn't understand was that 
    even if the password was perfect it was showing me wrong password
    idk why? Then I walked through the syntax again and found that an extraspace was there
    in my password input line that was causing trouble."""
print("Please Enter Your Password")
while True:
    pas = input("Enter the Password with length more than 8 but less than 20:")
    if(len(pas) < 8):
        print("Insufficient length Weak Password")
        continue
    elif(len(pas) > 20):
        print("Too long")
        continue
    digi_count = 0
    alpha_count = 0
    valid = True
    for i in range(0, len(pas), 1):
        if(pas[i] in "1234567890"):
            digi_count += 1
        elif(pas[i] in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"):
            alpha_count += 1
        else:
            print("No special character allowed only alpha numeric")
            valid = False
            break

    if(digi_count == 0 or alpha_count == 0 or valid == False):
        print("Weak Password. Please rewrite again")
        continue

    else:
        print("Strong Password")
        break