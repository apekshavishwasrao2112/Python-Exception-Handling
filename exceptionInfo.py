'''
-----------------Exception Handling------------------
-Exception is Runtime Error.
-Exceptoin handling use to avoid the abnormal termination.
-we can handle the exception using the following keyword:

1)try
-try block is used to monitor the code that might raise an exception.
-if exception occures the flow imejectly jump to  corresponding "except block".

2)except
-except block is used to catch andand handle specific type of exception that might
occer within the try block.
-Multiple except block can be use d to handle different exception types
 or generate the except or default except block that can accept any exception.

3)raise
-thsi keyword is used to explicitly trigger or "raise" an exception.

****        
Explicitly :  User create this error using "raise keyword" like: account balance can't be less than 1000. , etc.,
Implicitly : System create this error like: ZeroDivisonError , TypeError, etc.,
****
'''

#Ex.
num2=0
try:
    if num2==0:
        raise ZeroDivisionError
    
except ZeroDivisionError as x:
    print('some exception ', x)

print("thank you...")