'''
else block:-
       The else block's code executes  only if no exception is raised within the 
       corresponding try block.

finally :- finally block always executes, whether an error happens or not.
           used to releases resources (like : closing a file, database , or connection.)
'''

num=10
num2=2

try:
    print("hello")
    #result=num/num2
    #raise ZeroDivisionError()
    #print("result is : ", result)

except:
    print('hello exception')

else:
    print("hello else")

finally:
    print("hello finally")

'''
hello
hello else
hello finally

'''