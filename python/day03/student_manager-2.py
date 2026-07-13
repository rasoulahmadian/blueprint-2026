students = []


def add_student (name, students):
      students.append(name.lower())
      print(f"Student '{name}' added successfully.")



def print_students(students):
      print("\n=======STUDENTS======\n")
      for index, student in enumerate(students, start=1):
            print(f"{index}. {student}")
      print("\n=====================")



def student_exists(name, students):
    return name.lower() in students



def remove_student(name, students):
      students.remove(name.lower())



def count_students(students):
      return len(students)



def choose():
      return int(input("Choose: "))



def sort_students(students):
      students.sort()
      print("Sorted!")



def edit_students(students):
      old_name = input("Old name: ").lower()

      if student_exists(old_name, students):
            while True:
                  new_name = input("New name: ").lower()
                  if student_exists(new_name, students):
                        print("Student already exists.")
                        continue

                  else:
                        index = students.index(old_name)
                        students[index] = new_name
                        print("Updated!")
                        break

      else:
            print("Student NOT Found!")



def clear_list(students):
      is_sure = input("Are you sure? (y/n)")

      if is_sure.lower() == "y":
            students.clear()
            print("Cleared!")

      elif is_sure.lower() == "n":
            return
      
      else:
            print ("Invalid Choice!")



def print_menu():
      print("\n======= menu =======")
      print("1. Add Student")
      print("2. Show Students")
      print("3. Remove Student")
      print("4. Search Student")
      print("5. Count Students")
      print("6. Sort Students")
      print("7. Edit Students")
      print("8. Clear All Students")
      print("9. Exit")
      print("----------")


def main():
      while True:
            print_menu()

            choice = choose()

            if choice == 1:
                  student_name = input("Enter student name: ")
                  if student_exists(student_name, students):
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

                  if student_exists(search_name, students):
                        remove_student(search_name, students)
                        print("Student removed.")
                  else:
                        print("Student NOT Found!")



            elif choice == 4:
                  search_name = input("Enter student name: ")

                  if student_exists(search_name, students):
                        print("Student Found!")
                  else:
                        print("Stundent NOT Found!")
                  

            elif choice == 5:
                  print(f"Total students: {count_students(students)}")



            elif choice == 6:
                  sort_students(students)



            elif choice == 7:
                  edit_students(students)



            elif choice == 8:
                  clear_list(students)



            elif choice == 9:
                  break



            else:
                  print("Invalid choice!")






if __name__ == "__main__":
    main()