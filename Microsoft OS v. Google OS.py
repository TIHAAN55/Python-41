new_file = open('Code.txt', 'x')
new_file.close()

import os
print("Checking if my file exists or not.....")
if os.path.exists("Codin file.txt"):
    os.remove("Coding file.txt")
else:
    print("This file does not exist.")


my_file = open("Coding file.txt", 'w')
my_file.write("Hi! I am Bayern Mastermunchen and I am 126 years old.")
my_file.close()


os.remove('Coding file.txt')

os.rmdir('USELESS')