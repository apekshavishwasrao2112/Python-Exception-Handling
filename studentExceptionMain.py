from studentMarksException import* 

print("----------11th Admission Form------------")

stuname=input("\nEnter the Student Name:  ")
age=int(input("\nAge:"))

try:
  mob = int(input("\nEnter the Mobile Number: "))
  count = 0
  temp = mob
  while temp > 0:
    temp = temp // 10
    count += 1

  if count != 10:
    raise InvalidMobileNumber()
   
except InvalidMobileNumber as ex:
  print("User Exception : ", ex)
  exit()

  
caste=input("\nCaste: ")
clgname=input("\nEnter the College Name: ")
marks=float(input("\nEnter the 10th STD Marks % : "))#73
branch=int(input("\nSelect Branch: \n1)Science \n2)Commerce \n3)Arts \n: "))

selecte_branch=" "

if branch==1:
   try:
      if marks >=75:
        print("\nAdmission Successfully in Science Branch. ")
        
        selecte_branch="Branch: Science"
      
      elif marks <75:
          raise InvalidSelectionSci()
        
   except InvalidSelectionSci as ex:
      print("\nUser Exception: ", ex)
      exit()

elif branch==2:
    try:
      if marks >=55:
        print("\nAdmission Successfully in Commerce Branch. ")
        
        selecte_branch="Branch: Commerce"
          
      elif marks <55:
        raise InvalidSelectionComm()
        
    except InvalidSelectionComm as ex:
      print("\nUser Exception: ", ex)
      exit()

elif branch==3:
    try:
      if marks >=35:
       print("\nAdmission Successfully in Arts Branch. ")

       selecte_branch="Branch: Arts"
         
      
      elif marks <35:
        raise InvalidSelectionArts()
    
    except InvalidSelectionArts as ex:
      print("\nUser Exception: ", ex)
      exit()

else:
  print("\nInvalid Choice , Please Try Again...")
  exit()


print("\n----------Admission Confirmed------------")

print("\nStudent Name: ",stuname)
print("\nAge:\t",age)
print("\nMobile no.: ",mob)
print("\nCaste: ",caste)
print("\nCollege name: ",clgname)
print("\n10th STD Marks: ",marks)
if selecte_branch:
  print("\n", selecte_branch)

print("\n-------Welcome To Pune University---------")




      


