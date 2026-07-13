students = []


def add_student (name, students):
      students.append(name.lower())
      print("Student Added!")



def print_students(students):
      print("=================")
      for index, student in enumerate(students, start=1):
            print(f"{index}. {student}")
      print("=================")



def is_student(name, students):
    return name.lower() in students



def remove_student(name, students):
      students.remove(name.lower())




while True:
      print("1. Add Student")
      print("2. Show Students")
      print("3. Remove Student")
      print("4. Exit")

      choice = int(input("Choose: "))

      if choice == 1:
            student_name = input("Enter student name: ")
            if is_student(student_name, students):
                  print("Student already exists.")
            else:
                  add_student(student_name, students)



      elif choice == 2:
            if students:
                  print_students(students)
            else:
                 print("No students yet.")



      elif choice == 3:
            search_name = input("Enter student name: ")

            if is_student(search_name, students):
                  remove_student(search_name, students)
                  print("Student removed.")
            else:
                  print("Student not found.")



      elif choice == 4:
            break

      else:
            print("Invalid choice!")
      