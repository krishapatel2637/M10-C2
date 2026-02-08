f1 = open("Codingal.txt", "r")
f2 = open("two.txt", "w")

for line in f1:
    if line.find("Codingal") != 0 and line.find("Coding") != 0:
        f2.write(line)

f1.close()
f2.close()