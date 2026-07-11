from bankException import*

accno=int(input('Enter the Account Number: '))
custname=input('Enter the Customer Name: ')
try:
    age=int(input('Enter the Customer Age: ')) 
    if age<18:   #if any error ouccr in this if block the below if condition will not run , it will skip...
        raise InvalidAgeException()
    
    accbal=int(input('Enter the Account Balance: '))
    if accbal<1000:
        raise InvalidBalException()

except InvalidAgeException as ex:
    print('user exception is ', ex)
  
except InvalidBalException as ex:
    print('user exception is ', ex )

finally:
    print("\n------Bank of India---------")
#above both condition either run or not but this finally block will always run ...


