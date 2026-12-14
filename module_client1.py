import arthimetic
def main(): 

    value1 =int(input("Enter first value : "))
    value2 =int(input("Enter second value :"))
  
    ans = arthimetic.Addition(value1,value2)
    print("ADDITION IS : ",ans)
    ans = arthimetic.subtraction(value1,value2)
    print("SUBTRACTION IS :",ans)

 
if __name__=="__main__":
    main()