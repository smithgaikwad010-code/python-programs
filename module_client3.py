from arthimetic import  Addition,subtraction 
def main(): 

    value1 =int(input("Enter first value : "))
    value2 =int(input("Enter second value :"))
  
    ans = Addition(value1,value2)
    print("ADDITION IS : ",ans)
    ans = subtraction(value1,value2)
    print("SUBTRACTION IS :",ans)

 
if __name__=="__main__":
    main()