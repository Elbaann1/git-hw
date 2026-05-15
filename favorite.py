data = input('Enter your grades: ')
data = data.strip('[]').split(',')

i = 0
for mark in data:
    if int(mark.strip()) >= 50:
        i += 1

print("The passing subjects number is:", i) 