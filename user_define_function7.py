def Addition(no1,no2):
    result = 0
    result = no1 + no2
    return result

def subtraction(no1,no2):
    result = 0
    result = no1 - no2
    return result

def main(): 

    value1 =int(input("Enter first value : "))
    value2 =int(input("Enter second value :"))

    ans = Addition(value1,value2)
    print("ADDITION IS : ",ans)
    ans = subtraction(value1,value2)
    print("SUBTRACTION IS :",ans)
    
if __name__=="__main__":
    main()