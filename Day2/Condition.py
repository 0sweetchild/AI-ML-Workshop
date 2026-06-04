#conditional statement
#function to determine grade  based on score
def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
    
#test the function
score = 85  
grade = get_grade(score)
print(f"Score: {score}, Grade: {grade}")
