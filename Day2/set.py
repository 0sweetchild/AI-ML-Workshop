print ("----Sets in Python----")    
print("="*50)

#set automatically remove duplicates
Course_A = {"Alice", "Bob", "Charlie", "Diana"}
Course_B = {"Charlie", "Diana", "Eve", "Frank"}

print("Course A students:", Course_A)
print("Course B students:", Course_B)

#set operations (great for finding overlaps)
print("\nStudents in both courses :", Course_A & Course_B)
print("Students in either course:", Course_A | Course_B)
print(" Only in Course A:", Course_A - Course_B)
print(" Only in Course B:", Course_B - Course_A)


#Remove duplicates from a list using set
score_with_duplicates = [85, 90, 75, 85, 92, 90]    
unique_scores = set(score_with_duplicates)
print("Unique scores:", unique_scores)
