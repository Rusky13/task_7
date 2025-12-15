file = "2-МЗ-4.txt"

n = ""
print("Заполнение файла, для выхода введите stop")

while n != "stop":
    name = input("Введите фамилию: ")
    if name == "stop":
        break
    email = input("Введите email: ")
    if email == "stop":
        break
    with open(file, 'a') as f:
        f.write(str(name + '\t' + email + '\n'))

with open(file, 'r') as fr:
    for i, line in enumerate(fr):
        print(line)
    