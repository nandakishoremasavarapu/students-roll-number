students = {
    101: "gangadhar",
    102: "Nanda",
    103: "pavan"
}

roll_no = int(input("Enter your roll number: "))
name = input("Enter your name: ")

if roll_no in students:
    print("User already exists")
    print("Name:", students[roll_no])
    print("Roll No:", roll_no)
else:
    students[roll_no] = name
    print("User added successfully")
    print("Name:", name)
    print("Roll No:", roll_no)

print("Current Data:", students)
