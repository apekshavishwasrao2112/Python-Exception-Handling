lst=[10,20,30,40,0]
print("Enetr the number: ")

try:
    num=int(input("\nNum: "))
    print("hello")
    result=num/lst[0]
    print("Result is " , result)

except ZeroDivisionError:
    print("Cant't div by Zero, error....")

except IndexError:
    print("index out of rang")
except:
    print("some other exception ")

print("------------Thank You---------------------")