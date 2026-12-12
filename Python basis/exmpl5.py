#grade calc

def calculate_grade(student_name, mark1, mark2, mark3):
    if not isinstance (student_name, str):
         return "Student name should be a string"
    if student_name == "":
        return "Student name cannot be empty"
    
    mark = [mark1, mark2, mark3]
    
    if not all(isinstance(mar, int) for mar in mark):
        return "Mark should be integer"
    if any(mar < 0 for mar in mark):
        return "Marks should be greater than 0"
    if any(mar > 100 for mar in mark):
        return "Marks should be below 101"
    
    Total = mark1 + mark2 + mark3
    Average = round(Total / 3)
    Grade = Average
    if Average >= 90: 
       Grade ="A"
    elif Average >= 80: 
       Grade = "B"
    elif Average >= 70: 
        Grade ="C"
    elif Average >= 60: 
       Grade = "D" 
    else:
        Grade = "F"
    return(
            f"Student name: {student_name}\n"
            f"Total Mark: {Total}\n"
            f"Average Mark: {Average}\n"
            f"Grade: {Grade}\n"
            )  
    
print(calculate_grade('Madhu', 80, 88, 90))
print(calculate_grade('Raghu', 110, 88, 90))
print(calculate_grade('Madi', 0, 88, 90))
print(calculate_grade('Mathan', 80, 88, "90"))
print(calculate_grade('', 80, 88, 90))           