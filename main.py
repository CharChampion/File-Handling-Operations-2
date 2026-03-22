import os

with open("codingal.text", "r") as file:
    print(file.read())
    print(file.readline(12))
    print(file.readlines())
    for line in file:
        print(line)
    if os.path.exists("codingal.text"):
        print("File Exists.")
    else:
        file2 = open("demo.text", "x")