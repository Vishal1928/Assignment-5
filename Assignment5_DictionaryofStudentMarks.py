#Creates a dictionary where student names are keys and their marks are values.
# Asks the user to input a student's name.
# Retrieves and displays the corresponding marks.
# If the student’s name is not found, display an appropriate message.


students ={'vishal':89,'Nayan':87,'vijay':56,'Sanjay':77}
name = input("enter the Student Name: ")
if name in students:
    print("{}'s marks: {}".format(name, students[name]))
else:
    print("Sorry, no record found for '{}'.".format(name))