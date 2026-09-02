# 🐍 Python Fundamental Booster Project – Personal Data Collector

## 📌 Project Description

The **Personal Data Collector** is a beginner-friendly Python project designed to strengthen fundamental programming concepts. This project collects basic personal information from the user and performs simple operations on the collected data.

It demonstrates how Python handles different data types, user input, arithmetic operations, and memory addresses.

---

## 🎯 Project Objective

The main objective of this project is to practice and understand:

* Taking user input using `input()`
* Type conversion using `int()` and `float()`
* Working with variables
* Performing arithmetic operations
* Using Python data types
* Checking the data type using `type()`
* Checking the memory address using `id()`
* Using formatted strings (`f-strings`)
* Displaying multi-line text using triple quotes

---

## ⚙️ How the Project Works

The program asks the user to enter the following details:

1. Name
2. Age
3. Height
4. Favorite Number

After collecting the information, the program:

* Calculates the user's approximate birth year.
* Displays all entered details.
* Shows the data type of each variable.
* Displays the memory address of each variable using the `id()` function.
* Prints a personalized thank-you message.

---

## 🧠 Python Concepts Used

### 1. User Input

The `input()` function is used to collect information from the user.

```python
name = input("Enter your name: ")
```

---

### 2. Type Conversion

Since `input()` returns data as a string, type conversion is used for numerical values.

```python
age = int(input("Enter your age: "))
height = float(input("Enter your height: "))
```

---

### 3. Arithmetic Operation

The program calculates the birth year using the current year and age.

```python
birth_year = current_year - age
```

---

### 4. Data Types

The project demonstrates different Python data types:

* `str` → Name
* `int` → Age and Favorite Number
* `float` → Height

---

### 5. `type()` Function

The `type()` function is used to check the data type of a variable.

```python
print(type(age))
```

---

### 6. `id()` Function

The `id()` function displays the unique identity or memory reference of an object during program execution.

```python
print(id(age))
```

---

### 7. F-Strings

F-strings are used to create dynamic and readable output.

```python
print(f"Your birth year is {birth_year}")
```

---

## 🖥️ Sample Output

```text
Welcome to the Personal Data Collector

Enter your name: Shubham
Enter your age: 24
Enter your height: 5.8
Enter your favorite number: 7

Birth-Year: 2002
Name: Shubham
Age: 24
Height: 5.8
Favorite Number: 7

Thank you for providing your personal details.

Your birth year is 2002.

Thank you for using Personal Data Collector.

Good Bye!
```

---

## 📂 Project Structure

```text
Python-Fundamental-Booster/
│
├── personal_data_collector.py
└── README.md
```

---

## 🚀 Learning Outcome

After completing this project, beginners will have a better understanding of:

* Python variables
* Input and output operations
* Type casting
* Integer and float values
* Arithmetic operations
* Data types
* Object identity using `id()`
* String formatting

---

## 👨‍💻 Author

**Shubham Singh**

Python | Data Analytics | Data Science

---

⭐ This project is part of the **Python Fundamental Booster** series, created to practice and strengthen core Python programming concepts through simple hands-on projects.


