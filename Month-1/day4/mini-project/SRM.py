def addStudent(name, marks):
    if marks < 0 or marks > 100:
        print("Marks must be between 0 and 100")
    else:
        with open("students.txt", "a") as file:
            file.write(f"{name}, {marks}\n")
            print("Student saved successfully!\n")    

def viewStudent():
            average_marks = 0
            total_marks = 0
            count = 0
            try:
                with open("students.txt", "r") as file:
                    for line in file:
                        name, marks = line.strip().split(", ")
                        marks = int(marks)
    
                        print(f"{name} - {marks}")
                        total_marks += marks
                        count += 1
    
                    if count > 0:
                        average_marks = total_marks / count
                        print(f"Total marks:{total_marks}\n")
                        print(f"Average marks: {average_marks}\n")    
                    else:
                        print("No student records found.")    
            except FileNotFoundError:
                  print("No Student Record found.")


def main():
    state = 1
    while state:
        print("1.Add Student\n2.View Student\n3.Exit")
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid choice")
            continue
        print()
        if choice == 1:
            name = input("Student name: ")
            try:
                marks = int(input("Enter marks: "))
                addStudent(name, marks)
            except ValueError:
                print("Marks must be a valid number!")
            
        elif choice == 2:
            viewStudent()
        elif choice == 3:
            print("Program ended")
            state = 0
        else:
            print("Invalid choice")


main()    


