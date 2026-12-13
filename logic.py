

def calculate_total(score1, score2, score3):
    total = score1 + score2 + score3
    return total




def calculate_average(total):
    return round(total / 3, 2)

def assign_grade_and_status(average):
    if average >= 70:
        return "A" , "Pass"
    elif average >= 60 :
        return "B" , "Pass"
    elif average >= 50:
        return "C" , "Pass"
    elif average >= 45:
        return "D" , "Pass"
    elif average >= 40:
        return "E" , "Pass"
    else:
        return "F","Fail"

## print(f"grade: {assign_grade_and_status(65)[0]} status: {assign_grade_and_status(65)[1]}")

def validate_student_input(student_id,name,scores,existing_students):
    if student_id.strip() == "":
        return "Student ID cannot be empty."
    if name.strip() == "":
        return "Student name cannot be empty."
    for existing_student in existing_students:
        if existing_student["id"].lower() == student_id.lower():
            return "Student ID already exists."
    for score in scores:
        if score < 0 or score >100:
            return "Scores must be between 0 and 100."
    return None  # No validation errors

def create_student_record(student_id, name , score1, score2, score3,existing_students):
    student_id = student_id.strip()
    name = name.strip()
    validation_error = validate_student_input(student_id, name, [score1, score2, score3], existing_students)
    if validation_error:
        return None, validation_error
    else:
        total = calculate_total(score1, score2, score3)
        average = calculate_average(total)
        grade, status = assign_grade_and_status(average)
        student_record = {
            "id": student_id,
            "name": name,
            "score1": score1,
            "score2": score2,
            "score3": score3,
            "total": total,
            "average": average,
            "grade": grade,
            "status": status
        }
        return student_record,None

def find_student_by_id(students,target_id):
    for student in students:
        if student["id"].lower() == target_id.lower():
            return student
    return None

def get_class_summary(students):
    total_students = len(students)
    if total_students == 0:
        return {
            "count": 0,
            "class_average": 0,
            "highest": 0,
            "lowest": 0,
            "pass_count":0,
            "fail_count":0,
            "top_student":None,
            "support_list":[]
        }

    average_sum = 0
    for student in students:
        average_sum += student["average"]
    class_average = round(average_sum / total_students, 2)
    
    highest = students[0]["average"]
    lowest = students[0]["average"]
    for student in students:
        if student["average"] > highest:
            highest = student["average"]
        if student["average"] < lowest:
            lowest = student["average"]

    pass_count = 0
    fail_count = 0
    for student in students:
        if student["status"] == "Pass":
            pass_count += 1
        else:
            fail_count += 1
    top_student = students[0]
    support_list = []
    for student in students:
        if student["average"] == highest:
            top_student = student
        if student["status"] == "Fail":
            support_list.append(student)
    return {
        "count": total_students,
        "class_average": class_average,
        "highest": highest,
        "lowest": lowest,
        "pass_count": pass_count,
        "fail_count": fail_count,
        "top_student": top_student,
        "support_list": support_list
    }