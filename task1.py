def name():
  n=input("Enter your name : ")
  if(n==""):
   return name()
  else:
    return n


def roll_number():
  roll_number=int(input("Enter your roll number :"))
  if  roll_number in students:
    print("Please enter the unique roll number : ")
    return roll_number()
  else :
    return roll_number
  
def marks():
  mark=int(input("Enter the marks in between 0 and 100"))
  if(mark<0 or mark>100):
    print("please Enter the marks again")
    return marks()
  else:
    return mark
  
def grade(index):
  sum=0
  for i in range(0,3):
    sum+=students[index]["marks"][i]
  sum=sum/3
  if(sum>=90 and sum<=100):
    return "A+"
  elif(sum>=80 and sum<90):
    return "A"
  elif(sum>=70 and sum<80):
    return "B"
  elif(sum>=60 and sum<70):
    return "C"
  else:
    return "D"
  

def averages(index):
  sum=0
  for i in range(0,3):
    sum+=students[index]["marks"][i]
  return round(sum/3,2)
students = [
{"name": "Alice", "roll_no": 101, "marks": [85, 90, 78], "average": 84.33, "grade": "A"},
{"name": "Bob", "roll_no": 102, "marks": [70, 65, 72], "average": 69.0, "grade": "C"}
]
while True:
  select=input("Choose [a]dd, [l]ist, [s]earch, [u]pdate, [d]elete, [c]alculate grade, [r]ank, [t]statistics, [q]uit")
# ● Ask for name, roll number, and marks for 3 subjects.
  if(select=="a"):
# Validation:
# ○ Roll number must be unique and numeric
    name=name()
    name=name.capitalize()
    roll_number=roll_number()
    mark=[]
    sum=0
    for i in range (0,3):
      mark.append(marks())
      sum+=mark[i]
    average=sum/3
    students.append({"name":name,"roll_no":roll_number,"marks":mark,"average":average,"grade":""})
   
  
  elif (select=="l"):
    if(len(students)!=0):
       for i in range(len(students)):
         if(students[i]!=[]):
          print(i,") ", students[i]["name"]," (Roll :",students[i]["roll_no"],") - Marks : ",students[i]["marks"] ," - Avg : ",students[i]["average"]," - Grade :",students[i]["grade"])
    else:
      print("No students in the system")

  elif(select == "s"):
    name=input("Enter your name : ")
    roll_number=int(input("Enter your roll_number : "))
    name=name.capitalize()
    flag=False
    for i in range(len(students)):
      if(students[i]["name"]==name and students[i]["roll_no"]==roll_number):
        print(i,") ", students[i]["name"]," (Roll :",students[i]["roll_no"],") - Marks : ",students[i]["marks"] ," - Avg : ",students[i]["average"]," - Grade :",students[i]["grade"])
        flag=True
  
    if(flag==False):
       print("No students found")
  
  elif(select=="u"):
    index=int(input("Enter the student index: "))
    if(index<0 or index > len(students)):
      print("you enter the invalid index")
    else:
      mark=[]
      sum=0
      for i in range(3):
       mark.append(marks())
       sum+=mark[i]

      average=sum/3
     
      students[index]["marks"]=mark
      students[index]["average"]=average
      grades=grade(index)
      students[index]["grade"]=grades
      print("Updated successfully")
   
  elif(select=="d"):
    index=int(input("Enter student index : "))
    if(index<0 or index > len(students)):
      print("you enter the invalid index")
    else:
      students[index]=[]
      print("student deleted successfully")


  elif(select=="c"):
    index=int(input("Enter the index : "))
    if(index<0 or index > len(students)):
      print("you enter the invalid index")
    else:
      average=averages(index)
      grades=grade(index)
      students[index]["average"]=average
      students[index]["grade"]=grades
      print("calculated successfully")

  elif(select=="r"):
    for i in range(len(students)):
        print(i,") ", students[i]["name"]," (Roll :",students[i]["roll_no"],") - Marks : ",students[i]["marks"] ," - Avg : ",students[i]["average"]," - Grade :",students[i]["grade"])



  elif(select=="t"):
    sum=0
    a_=0
    a=0
    b=0
    c=0
    d=0
    max=0
    min=0
    for i in range(len(students)):
      sum+=students[i]["average"]
      if(max<students[i]["average"]):
        max=students[i]["average"]
      if(min>students[i]["average"]):
        min=students[i]["average"]
      if(students[i]["grade"]=="A+"):
        a_=a_+1
      elif(students[i]["grade"]=="A"):
        a=a+1
      elif(students[i]["grade"]=="B"):
        b=b+1
      elif(students[i]["grade"]=="C"):
        c=c+1
      else:
        d=d+1
    print("Class Average : ",round(sum/len(students),2))
    print("No of students having grade A+ ",a_)
    print("No of students having grade A ",a)
    print("No of students having grade B ",b)
    print("No of students having grade C ",c)
    print("No of students having grade D ",d)
    print("Highest average ",max)
    print("lowest average ",min)
      

  elif(select=="q"):
    break
  else :
    print("Invalid option")