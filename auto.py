import sys

if len(sys.argv)==3:
  script_name = sys.argv[0]
  name = sys.argv[1]
  rollno = sys.argv[2]
  print("user provided input values: ")
else:
  script_name = sys.argv[0]
  name = "anusha"
  rollno = "16"
  print("No input Given -- using default values:")
print("Script Name: ", script_name)
print("Student Namw: ", name)
print("Roll Number: ", rollno)
