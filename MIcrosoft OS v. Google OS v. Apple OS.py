with open('Coding file.txt', 'w') as file:
    file.write('Hi! I am Mastermunchen and I am 126 years old. My birthday is on 27th of May.')
file.close()

with open('Coding file.txt', 'r') as file:
    data = file.readlines()
    print("Words in the file are....")
    for line in data:
        word = line.split()
        print(word)
file.close()