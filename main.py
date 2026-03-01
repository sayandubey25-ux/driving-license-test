age=int(input("How old are you? "))
if age<17:
    print("You are too young to drive!")
else:
    print("You are of an eligible age to drive.")
    marks=int(input("Did you pass your Driving Theory test?  (answer 1 for 'yes' or 2 for 'no') "))
    if marks==2:
        print("You are not eligible to drive.")
    elif marks!=1 and marks!=2:
        print("Not a valid choice.")
    else:
        print("You are eligible to Drive.")
        skill=int(input("How many months have you been driving for? "))
        if skill<6:
            print ("I doubt your abilities to pass. :(")
        else:
            print("Well done, after you complete your test, you may legally be permitted to drive.")