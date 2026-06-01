print ("Hello World")

name = "RAM"
faculty = "AI-ML Workshop"
dob = "01-01-2000"

#string concatenation
print ("My name is " + name + " and I am attending " + faculty + ". I was born on " + dob)
print (f"Hello, {name}!")


# numeric and boolean variables
age = 24
is_student = True
gpa = 3.5
print(f"Type of name: {type(name)}")
print(f"Type of age: {type(age)}")
print(f"Type of is_student: {type(is_student)}")
print(f"Type of gpa: {type(gpa)}")
#list
name,faculty,dob ,age,is_student,gpa = ["RAM","AI-ML Workshop","01-01-2000",24,True,3.5]  



#swap variables
x,y = 10,20
print(f"Before swapping: x={x}, y={y}")
x,y = y,x
print(f"After swapping: x={x}, y={y}")

#unpack lists
student_info = ["Charlie", "27", "88.0"]
name, age, score = student_info
print("unpscked name:", name,age, score)

name1, others = student_info
print("name1:", name1)
print("others:", others)


#accessing list elements
print("First element:", student_info[0])
print("Last element:", student_info[-1])

#list comprehension




# #Tuples cannot be changed after they are created
# student_tuple = ("Charlie", "27", "88.0","Computer Science")
# print("First element of tuple:", student_tuple[0])

# #Accesssing tuple elements
# print("Name", student_record[0] )
# print("Age", student_record[1] )

# #Tuple unpackaging 
# name, age, score, department = student_record
# print("\nUnpacked Tuple:", name, "is", age, "years old with a score of", score, "in the", department, "department.")




# Tuples cannot be changed after they are created
student_tuple = ("Charlie", "27", "88.0", "Computer Science")
print("First element of tuple:", student_tuple[0])

print("---")

# Accessing tuple elements (Fixed variable name)
print("Name:", student_tuple[0])
print("Age:", student_tuple[1])

# Tuple unpacking (Fixed variable name)
name, age, score, department = student_tuple
print("\nUnpacked Tuple:", name, "is", age, "years old with a score of", score, "in the", department, "department.")