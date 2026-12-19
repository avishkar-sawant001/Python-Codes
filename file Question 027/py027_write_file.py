def save_student(name,age,course):
    with open("student.txt", "w", encoding="utf-8") as file:
        file.write(f"Name : {name}\n")
        file.write(f"Age : {age}\n")
        file.write(f"Course : {course}\n")
    print("All Data Saved")

save_student("Avishkar", 19, "BSc IT")
save_student("Hello", 21, "BSc CS")
