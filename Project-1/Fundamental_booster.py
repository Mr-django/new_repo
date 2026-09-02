print('''Welcome to the personal Data Collector\n
We have to collect to personal data\n
and performing some opertion on it \n
and checking there data types and memory address''')

name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height: "))
fav_num = int(input("Enter your favorite number: "))

current_year = 2026
birt_year = current_year - age

print("Birth-Year: ", birt_year)
print(type(birt_year))
print(id(birt_year))

print("Name: ", name)
print(type(name))
print(id(name))

print("Age: ", age)
print(type(age))
print(id(age))

print("height: ", height)
print(type(height))
print(id(height))

print("fav-Name: ", fav_num)
print(type(fav_num))
print(id(fav_num))


print(f"""Thank you!! for putting your personal details \n
your birth year is {birt_year},\n
Thank you for using personal data collector.\n
Good Bye!
""")