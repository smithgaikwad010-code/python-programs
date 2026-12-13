age = int(input("Enter age of customer : "))

if((age >= 0 ) and (age <= 10)):

    print("FREE ENTRY")

elif((age >= 11) and (age <= 14)):

    print("TICKET PRICE 1k")

elif((age >= 41) and (age <= 65)):

    print("TICKET PRICE 500")

else:
    print("TICKET PRICE 500")
