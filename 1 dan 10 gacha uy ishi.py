
#1- uy ishi=====================================================================


davlat = ("O'zbekiston", "Qozog'iston", "Turkiya", "Germaniya", "Yaponiya")

for i in davlat:
  print(i)


#2- uy ishi=====================================================================
    
  
numbers = (12, 7, 24, 9, 15, 30, 4, 18)
num = ()

num = tuple(i for i in numbers if i > 10)
print(num)



#3- uy ishi=====================================================================


users = ("ali", "vali", "sardor", "jasur", "aziz")
num = ()

num = tuple(i.capitalize() for i in users)

print(num)
    

#4- uy ishi=====================================================================


numbers = (5, 12, 7, 12, 8, 12, 3, 15, 12)
count = 0
for i in numbers:
  if i == 12:
    count +=1

print(count)


#5- uy ishi=====================================================================


words = ("olma", "anor", "banan", "uzum", "shaftoli")

for i in words:
  print(i[-1])


#6- uy ishi=====================================================================


numbers_list = []
count = 0

for i in range(6):
  num = int(input("Son kiriting: "))
  numbers_list.append(num)

num = tuple(numbers_list)

for s in num:
  if s % 2 == 0:
    count += s
    
print("Tuple:", numbers_list)
print("Yig'indi:",count)


#7- uy ishi=====================================================================


words = ("kitob", "maktab", "dasturlash", "kompyuter")
list = []

for i in words:
  for s in i:
    if s in "aouie":
      list.append(s)

print("Unli hariflar: ", list)


#8- uy ishi=====================================================================
    
  
words = ("olma", "kompyuter", "kitob", "dasturlash", "python")

uzun = words[0]

for i in words:
  if len(i) > len(uzun):
    uzun = i

print("Uzun so'z:",uzun)


#9- uy ishi=====================================================================


numbers = (14, 7, 22, 9, 31, 16, 5, 40, 11)
juft = 0
toq = 0
max = 0
min = 0
for i in numbers:
  if i %2 == 0:
    juft += 1
    max += i
  else:
    toq += 1
    min += i

print("juft sonlar soni: ",juft)
print("toq sonlar soni: ",toq)
print("juft sonlar yig'indisi: ",max)
print("toq sonlar yig'indisi: ",min)
    

#10- uy ishi=====================================================================


grades = (5, 4, 3, 5, 2, 4, 5, 3, 4, 5)
baho5 = 0
baho4 = 0
baho3 = 0
baho2 = 0
jami = 0

for i in grades:
  jami += i
  if i == 5:
    baho5 +=1
  elif i == 4:
    baho4 += 1
  elif i == 3:
    baho3 += 1
  elif i ==2:
    baho2 += 2

ortacha = jami / len(grades)
print("5 baho:", baho5)
print("4 baho:", baho4)
print("3 baho:", baho3)
print("2 baho:", baho2)
print("O'rtacha baho:", ortacha)


