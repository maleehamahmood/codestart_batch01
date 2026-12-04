# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 05: Dictionaries & Sets (Session 05)
# ============================================================
#
#  Name            : Maleeha Mahmood
#  GitHub username : maleehamahmood
#  Date            : 1/12/2026
#
#  ⚠ BEFORE YOU START
#  Practise the Session 05 examples and the Week 3 Reference
#  Guide first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_05.py   (no spaces)
#                    e.g. ali_raza_task_05.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 4 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================


# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# Write your prediction for each snippet. Then copy the code
# below, run it, and check.
#
# 1)  d = {"a": 1, "b": 2}
#     print(d["b"])
#     My prediction: 2
d = {"a": 1, "b": 2}
print(d["b"])
# 2)  d = {"a": 1}
#     print(d.get("z", 0))
#     My prediction: 0
d = {"a": 1}
print(d.get("z", 0))
# 3)  d = {"x": 5}
#     d["x"] = 9
#     print(d)
#     My prediction: 9
d = {"x": 5}
d["x"] = 9
print(d)
# 4)  print(len({"a": 1, "a": 2}))
#     My prediction: 1
print(len({"a": 1, "a": 2}))
# 5)  print(len({1, 2, 2, 3}))
#     My prediction: 3
print(len({1, 2, 2, 3}))
# 6)  print(sorted({1, 2} | {2, 3}))
#     My prediction: [1,2,3]
print(sorted({1, 2} | {2, 3}))

# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# This program should print Ali's marks, add Omar with 64,
# print every name with its marks, and add 5 to a SET called
# seen. It has 4 bugs.
#
#     marks = {"Ali": 72, "Sara": 95}
#     print(marks["ali"])
#     marks.append("Omar", 64)
#
#     for name, m in marks:
#         print(name, m)
#
#     seen = {}
#     seen.add(5)
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.
marks = {"Ali": 72, "Sara": 95}
print(marks["Ali"]) #match case by making A capital
marks.update ({"Omar" : 64}) #use update not append in dictionary and add :

for name, m in marks.items():
    print(name,m)

seen = set #define seen as a set
seen.add(5)

# ------------------------------------------------------------
# Exercise 3: Word frequency counter
# ------------------------------------------------------------
# Write a program that:
#   1. Asks for a sentence
#   2. Makes it lowercase and splits it into words
#   3. Counts each word with a dictionary and .get()
#   4. Prints each word and its count
#   5. Prints how many UNIQUE words there are (use a set)
#
# Example:
#   Sentence: The cat and the hat
#   the: 2
#   cat: 1
#   and: 1
#   hat: 1
#   Unique words: 4
#
# Bonus: also print the most common word.
#
# Write your code below:
sentence = input("Sentence: ").lower()
words = sentence.split()
count = {}
for word in words:
    count[word] = count.get(word, 0) + 1

for word, count in count.items():
    print(word, count)

unique_words = set(words)
print("Unique words:", len(unique_words))

# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Student dictionary
# ------------------------------------------------------------
# 1. Make a dictionary of 5 students and their marks.
# 2. Add a 6th student.
# 3. Update one student's marks.
# 4. Delete one student (use del or pop).
# 5. Print every student and marks using .items().
# 6. Print the topper (name and marks) and the class average.
#
# Example (last two lines):
#   Topper: Sara (95)
#   Average: 78.5   (yours will depend on your marks)
#
# Write your code below:
marks = {"Mariam" : 76 , "Mahek" : 83 , "Maleeha" : 92 , "Jannat" : 95 , "Sara" : 52} 
marks.update({"Hadiya" : 78})
marks["Mahek"] = 97
del marks["Sara"]
print(marks.items())
topper = max(marks, key=marks.get)
average = sum(marks.values()) / len(marks)
print("Topper:", topper, "(", marks[topper], ")")
print("Average:", average)
# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# Write your prediction first, then run the code to check.
# If your prediction was wrong, write one line explaining why.
#
# 1)  d = {"a": 1, "b": 2}
#     print(list(d.keys()))
#     My prediction: ['a', 'b']
d = {"a": 1, "b": 2}
print(list(d.keys()))
# 2)  d = {"a": 1}
#     d["b"] = d.get("b", 0) + 1
#     print(d)
#     My prediction: {'a': 1, 'b': 1}
d = {"a": 1}
d["b"] = d.get("b", 0) + 1
print(d)
# 3)  print("a" in {"a": 1, "b": 2}, 1 in {"a": 1, "b": 2})
#     My prediction: True False
print("a" in {"a": 1, "b": 2}, 1 in {"a": 1, "b": 2})
# 4)  s = {3, 1, 3, 2}
#     s.add(1)
#     print(len(s))
#     My prediction: 3
s = {3, 1, 3, 2}
s.add(1)
print(len(s))
# 5)  print(sorted({1, 2, 3} & {2, 3, 4}))
#     My prediction: [2, 3]
print(sorted({1, 2, 3} & {2, 3, 4}))
# 6)  student = {"name": "Ali", "marks": [72, 80]}
#     print(student["marks"][1])
#     My prediction: 80
student = {"name": "Ali", "marks": [72, 80]}
print(student["marks"][1])

# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# This program should count how many times each fruit
# appears, print the counts, and print the unique fruits
# in sorted order. It has 4 bugs.
#
#     fruits = ["apple", "mango", "apple", "kiwi"]
#     count = {}
#     for f in fruits:
#         count[f] = count[f] + 1
#
#     for fruit, n in count.item():
#         print(fruit, n)
#
#     unique = set(fruits)
#     print(unique[0])
#     print(sorted(unique)
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.
fruits = ["apple", "mango", "apple", "kiwi"]
count = {}
for i in fruits:
    count[i] = count.get(i, 0) + 1 #use get

for fruit, n in count.items(): #use items instead of item
    print(fruit, n)

unique = set(fruits)
print(list(unique)[0]) #use list for indexing
print(sorted(unique)) #add closing bracket

# ------------------------------------------------------------
# Task 4: Phone book
# ------------------------------------------------------------
# Write a menu that repeats (while True):
#   1. Add contact     -> ask for a name and number, save it
#   2. Search contact  -> ask for a name; use .get() to print
#                         the number or "Not found"
#   3. Delete contact  -> remove it (print a message if it
#                         isn't there)
#   4. Show all        -> print every name and number
#   5. Quit            -> break
#
# Example:
#   1) Add  2) Search  3) Delete  4) Show  5) Quit
#   Choose: 1
#   Name: Ali
#   Number: 0300-1234567
#   Choose: 2
#   Name: Sara
#   Not found
#
# Write your code below:
name = input("Name: ")
number = input("Number: ")
contacts = {}
while True:
    print("1) Add  2) Search  3) Delete  4) Show  5) Quit")
    choice = input("Choose: ")
    if choice == "1":
        name = input("Name: ")
        number = input("Number: ")
        contacts[name] = number
    elif choice == "2":
        name = input("Name: ")
        print(contacts.get(name, "Not found"))
    elif choice == "3":
        name = input("Name: ")
        if name in contacts:
            del contacts[name]
            print(f"{name} deleted.")
        else:
            print("Not found")
    elif choice == "4":
        for name, number in contacts.items():
            print(name, number)
    elif choice == "5":
        break
    else:
        print("Invalid choice. Please try again.")

# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Solve a small problem from YOUR field using dictionaries or
# sets. Choose ONE option (or create your own):
#
#   Option A: Base counter
#     Ask for a DNA sequence. Count A, T, G and C with a
#     dictionary and print each count.
#     Example: ATGCAT -> {'A': 2, 'T': 2, 'G': 1, 'C': 1}
#
#   Option B: Compare two species lists
#     Make two sets of species found at two sites. Print the
#     species found at both sites, at only site 1, and the
#     total number of different species.
#
#   Option C: Your own idea
#     Any problem from your subject that uses a dict or set.
#     Describe it in a comment first.
#
# Write your code below:
dna = input("Enter a DNA sequence: ").upper()
count = {}
for i in dna:
    if i in ['A', 'T', 'G', 'C']:
        count[i] = count.get(i, 0) + 1
    elif i not in ['A', 'T', 'G', 'C']:
        print(f"Invalid characters. Enter valid DNA sequence.")
        break
print(count)