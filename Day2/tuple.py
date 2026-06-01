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