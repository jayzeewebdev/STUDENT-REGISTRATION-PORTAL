#PRACTICAL FIELDS OF CLASSES

import sys
import re

def safe_input(prompt):
  while True:
    student_data = input(prompt).strip()
    if student_data.lower() == 'quit':
      print('Exiting the programm, Goodbye!')
      sys.exit()

    if student_data == '':
      print('Error, the field cannot be empty')
      print('Enter something')
      continue  

    return student_data      

class Student:
  total_num_of_students = 0
  curricullum_year = 2026
  valid_courses = ['software developer', 'hr management', 'admin clerk', 'salesman', 'teaching', 'actural sciences']

  def __init__(self, name, surname, age, student_id, course, is_registered):

    while not re.fullmatch(r"[A-Za-z '-]+", name):
      print("Name can't contain numbers and special characters.")
      name = safe_input('Enter your name: ').title()

    while not re.fullmatch(r"[A-Za-z '-]+", surname):
      surname = safe_input('Enter your name: ')

    while course not in self.valid_courses:
       
       print("We don't offer the course you choose.")
       print("Choose from this courses that follows...")
       print(f"Valid courses: {self.valid_courses}")
       course = safe_input('Your course? ').lower()

    

    self.name = name
    self.surname = surname
    self.age = age
    self.id = student_id
    self.course = course
    self.is_registered = is_registered

  def __str__(self):
        return (f"Student ID: {self.id}\n"
                f"Name: {self.name} {self.surname}\n"
                f"Age: {self.age}\n"
                f"Course: {self.course}\n"
                f"Registered: {'Yes' if self.is_registered else 'No'}"
        )
class StudentDatabase:
  def __init__(self,):
  
   self.students = {}

   

  def add_students(self):
    name = safe_input('Enter your name: ').title()
    while not re.fullmatch(r"[A-Za-z '-]+", name):
      print("Name can't contain numbers.")
      name = safe_input('Enter your name: ')

    surname = safe_input('Enter your surname: ').title()

    age = safe_input('How old are you? ')

    student_id = safe_input('Your id please: ')
    if student_id in self.students:
      print('Error, the ID already exist!')
      print('Try a uniquie ID please!')

    course = safe_input('Your course? ').lower()

    student = Student(name, surname, age, student_id, course, True)

    self.students[student_id] = student

    print(f"successfully added {name}")
    print('\n')

    Student.total_num_of_students += 1
    print('The total number of students registered so far is')
    print(f"TOTAL STUDENTS: {Student.total_num_of_students}")


  def view_students(self):
    if not self.students:
      print('No students found from the data.')
      return

    for student_id, student in self.students.items():
        print('The following are the students registered this year')
        print('\n')
        print(f"ID: {student_id}")
        print(f"Name: {student.name}") 
        print(f"Surname: {student.surname}")
        print(f"Age: {student.age}")
        print(f"Course: {student.course}")


  def search_students(self):
    id_search = safe_input('Search for a student using an ID: ')

    if not self.students:
      print('There are no students in the database')
   
    elif id_search in self.students:
     student = self.students[id_search]

     print(f"\nSTUDENT INFO")
     print(f"ID: {student.id}")
     print(f"Name: {student.name}")
     print(f"Surname: {student.surname}")
     print(f"Age: {student.age}")
     print(f"Course: {student.course}")
     print(f"Registered: {'Yes' if student.is_registered else 'no'}'\n")
    
    else:
      print('Student not found!') 

  def update_students(self):
    pass

  def delete_students(self):
    pass

  def quit_registration(self):
    print('Goodbye!')
    sys.exit()

db = StudentDatabase()

print('\n===== WELCOME TO STUDENT REGISTRATION PORTAL ======')
print('\n')
print('----- MENU -----')
print('1. ADD STUDENTS')
print('2. VIEW STUDENTS')
print('3. SEARCH STUDENTS')
print('4. UPDATE STUDENTS')
print('5. DELETE STUDENTS')
print('6. QUIT REGISTRATION')
print('\n')

actions = {
       '1': db.add_students,
       '2': db.view_students,
       '3': db.search_students,
       '4': db.update_students,
       '5': db.delete_students,
       '6': db.quit_registration
}

while True:


    choice = safe_input('CHOOSE YOUR OPTION HERE: ').strip()
    
    if choice in actions:
        actions[choice]()   # <-- call the function
        
        if choice == '6':   # quit option
            break
    else:
        print("Invalid option, try again.")