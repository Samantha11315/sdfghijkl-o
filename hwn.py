new_file = open('Now_File.txt', 'x')
new_file.close()

import os
print("Checking if my_file exists or not....")
if os.path.exists("my_file.txt"):
    os.remove("my_file")
else:
    print("The file does not exist")

my_file = open("my_file.txt", "w")
my_file.write("Hi! I am Cat and I am 67 years old.")
my_file.close()

os.remove('Codingal.txt')
os.rmdir('Folder')