print("Enetr the 2 Numbers: ")

try:
    print('hello')
    num1=int(input("Num1: "))
    num2=int(input("\nNum2: "))
    result=num1/num2
    print("Result is " , result)

except ZeroDivisionError:
    print("can't div by zero.")

except:     #except:ValueError
    print("some exception....")

print('Thank You...')