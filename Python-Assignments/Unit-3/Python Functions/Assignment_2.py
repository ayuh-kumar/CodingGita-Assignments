# # Python Functions — Parameters, Arguments, Return Values, Default and Keyword Arguments

# # Part A — Output Guessing Questions

# # Section 1 — Parameters, Arguments, and Basic Return Values

# # Q1
# def show_details(name, age):
#     print("Name:", name)
#     print("Age:", age)

# show_details("Riya", 19)
# show_details("Aman", 20)
# # Output:
# # Name: Riya
# # Age: 19
# # Name: Aman
# # Age: 20

# # Q2
# def calculate_sum(a, b):
#     return a + b

# answer = calculate_sum(12, 8)
# print("Answer:", answer)
# print(calculate_sum(5, 7))
# # Output:
# # Answer: 20
# # 12

# # Q3
# def multiply(a, b):
#     result = a * b
#     return result

# multiply(4, 5)
# print("Function completed")
# # Output:
# # Function completed

# # Q4
# def square(number):
#     return number * number

# result = square(5)
# final_result = result + 10

# print(result)
# print(final_result)
# # Output:
# # 25
# # 35

# # Q5
# def calculate(number):
#     return number + 5, number * 2

# first, second = calculate(10)

# print(first)
# print(second)
# print(first + second)
# # Output:
# # 15
# # 20
# # 35


# # Section 2 — Returning Values and Reusing Them

# # Q6
# def get_price(price, quantity):
#     return price * quantity

# bill_1 = get_price(50, 3)
# bill_2 = get_price(20, 4)

# print("Bill 1:", bill_1)
# print("Bill 2:", bill_2)
# print("Total:", bill_1 + bill_2)
# # Output:
# # Bill 1: 150
# # Bill 2: 80
# # Total: 230

# # Q7
# def add(a, b):
#     return a + b

# def double(number):
#     return number * 2

# answer = double(add(5, 3))
# print(answer)
# # Output:
# # 16

# # Q8
# def rectangle(length, breadth):
#     area = length * breadth
#     perimeter = 2 * (length + breadth)
#     return area, perimeter

# a, p = rectangle(6, 4)

# print("Area:", a)
# print("Perimeter:", p)
# # Output:
# # Area: 24
# # Perimeter: 20

# # Q9
# def get_discount(price):
#     return price * 10 / 100

# discount = get_discount(500)
# final_price = 500 - discount

# print("Discount:", discount)
# print("Final price:", final_price)
# print("Double discount:", discount * 2)
# # Output:
# # Discount: 50.0
# # Final price: 450.0
# # Double discount: 100.0

# # Q10
# def first_function(number):
#     print(number * 2)

# def second_function(number):
#     return number * 2

# result_1 = first_function(6)
# result_2 = second_function(6)

# print("First result:", result_1)
# print("Second result:", result_2)
# # Output:
# # 12
# # First result: None
# # Second result: 12


# # Section 3 — Default Arguments

# # Q11
# def greet(name, message="Welcome"):
#     print(message, name)

# greet("Rohan")
# greet("Meera", "Good Morning")
# # Output:
# # Welcome Rohan
# # Good Morning Meera

# # Q12
# def calculate_bill(units, rate=5):
#     return units * rate

# print(calculate_bill(10))
# print(calculate_bill(10, 8))
# print(calculate_bill(5))
# # Output:
# # 50
# # 80
# # 25

# # Q13
# def calculate_salary(basic, bonus=1000, deduction=500):
#     return basic + bonus - deduction

# print(calculate_salary(20000))
# print(calculate_salary(20000, 3000))
# print(calculate_salary(20000, 3000, 1000))
# # Output:
# # 20500
# # 22500
# # 22000

# # Q14
# def calculate_total(price, quantity=2):
#     total = price * quantity
#     return total

# amount = calculate_total(150)
# print(amount)

# amount = calculate_total(150, 4)
# print(amount)
# # Output:
# # 300
# # 600

# # Q15
# def make_message(name, course="Python", institute="ABC College"):
#     return name + " is learning " + course + " at " + institute

# print(make_message("Asha"))
# print(make_message("Kabir", "Java"))
# print(make_message("Neha", "C++", "XYZ Institute"))
# # Output:
# # Asha is learning Python at ABC College
# # Kabir is learning Java at ABC College
# # Neha is learning C++ at XYZ Institute


# # Section 4 — Keyword Arguments

# # Q16
# def student(name, age, course):
#     print(name)
#     print(age)
#     print(course)

# student(age=18, course="B.Tech", name="Arjun")
# # Output:
# # Arjun
# # 18
# # B.Tech

# # Q17
# def calculate(a, b, c):
#     return a + b * c

# print(calculate(c=4, a=2, b=3))
# print(calculate(b=5, c=2, a=10))
# # Output:
# # 14
# # 20

# # Q18
# def calculate_amount(price, quantity, discount):
#     total = price * quantity
#     return total - discount

# amount = calculate_amount(discount=50, quantity=3, price=200)
# print("Payable amount:", amount)
# # Output:
# # Payable amount: 550


# # Section 5 — Combining Positional, Keyword, and Default Arguments

# # Q19
# def order(item, quantity=1, price=100):
#     return quantity * price

# print(order("Pen"))
# print(order("Notebook", 3))
# print(order("Bag", 2, 500))
# # Output:
# # 100
# # 300
# # 1000

# # Q20
# def introduce(name, age, city):
#     print(name, "is", age, "years old and lives in", city)

# introduce("Rahul", city="Ahmedabad", age=19)
# # Output:
# # Rahul is 19 years old and lives in Ahmedabad


# # Part B — Find and Correct the Mistakes

# # Q21
# # Mistake: `input()` returns strings, so `a + b` concatenated "10" and "20" into "1020" instead of adding numbers.
# def calculate_sum(a, b):
#     return a + b

# num_1 = int(input("Enter first number: "))
# num_2 = int(input("Enter second number: "))

# result = calculate_sum(num_1, num_2)
# print("Sum:", result)
# # Output (for inputs 10 and 20):
# # Sum: 30

# # Q22
# # Mistake: The function requires two arguments (`price` and `quantity`), but only one (`50`) was passed, causing a TypeError.
# def calculate_total(price, quantity):
#     return price * quantity

# total = calculate_total(50, 4)
# print("Total:", total)
# # Output:
# # Total: 200

# # Q23
# # Mistake: The function used `print()` instead of `return`, so `result` received `None`.
# def calculate_square(number):
#     return number * number

# result = calculate_square(6)
# print("Square:", result)
# # Output:
# # Square: 36

# # Q24
# # Mistake: A default parameter (`quantity=1`) cannot come before a non-default parameter (`price`), causing a SyntaxError.
# def calculate_price(price, quantity=1):
#     return price * quantity

# print(calculate_price(100))
# print(calculate_price(100, 3))
# # Output:
# # 100
# # 300

# # Q25
# # Mistake: The keyword argument `qty` does not match the parameter name `quantity`, causing a TypeError.
# def calculate_total(price, quantity):
#     return price * quantity

# result = calculate_total(price=80, quantity=5)
# print("Total:", result)
# # Output:
# # Total: 400

# # Q26
# # Mistake: A positional argument (`19`) cannot follow a keyword argument (`name="Riya"`), causing a SyntaxError.
# def display_student(name, age, course):
#     print("Name:", name)
#     print("Age:", age)
#     print("Course:", course)

# display_student("Riya", 19, course="B.Tech")
# # Output:
# # Name: Riya
# # Age: 19
# # Course: B.Tech

# # Q27
# # Mistake: `tax` (the percentage 5) was added to `amount` instead of `tax_amount` (the calculated tax 50.0).
# def calculate_bill(amount, tax=5):
#     tax_amount = amount * tax / 100
#     return amount + tax_amount

# print("Bill:", calculate_bill(1000))
# # Output:
# # Bill: 1050.0

# # Q28
# # Mistake: `discount` and `price` were passed in the wrong order. Python runs without error because both are valid numbers, so it treats 10 as the price and 1000 as the discount percentage.
# def calculate_final_price(price, discount):
#     discount_amount = price * discount / 100
#     return price - discount_amount

# price = 1000
# discount = 10

# result = calculate_final_price(price, discount)
# print("Final price:", result)
# # Output:
# # Final price: 900.0

# # Q29
# # Mistake: Positional argument `60` was placed after keyword argument `amount=500`, causing a SyntaxError.
# def calculate_delivery(amount, delivery_charge=40):
#     return amount + delivery_charge

# total = calculate_delivery(500, delivery_charge=60)
# print("Final amount:", total)
# # Output:
# # Final amount: 560

# # Q30
# # Mistake: The function returns 2 values (`total`, `average`), but 3 variables (`total, average, percentage`) were unpacked, causing a ValueError.
# def calculate_marks(mark_1, mark_2, mark_3):
#     total = mark_1 + mark_2 + mark_3
#     average = total / 3
#     return total, average

# total, average = calculate_marks(70, 80, 90)

# print("Total:", total)
# print("Average:", average)
# # Output:
# # Total: 240
# # Average: 80.0


# # Part C — Statement-Based Programming Questions

# # Section 1 — Parameters and Return Values

# # Q31
# def calculate_bill(price, quantity):
#     return price * quantity

# print("Bill 1:", calculate_bill(50, 3))
# print("Bill 2:", calculate_bill(120, 2))
# print("Bill 3:", calculate_bill(75, 4))
# # Output:
# # Bill 1: 150
# # Bill 2: 240
# # Bill 3: 300

# # Q32
# def convert_time(total_minutes):
#     hours = total_minutes // 60
#     minutes = total_minutes % 60
#     return hours, minutes

# h, m = convert_time(135)
# print("Hours:", h)
# print("Minutes:", m)

# h, m = convert_time(60)
# print("Hours:", h)
# print("Minutes:", m)

# h, m = convert_time(245)
# print("Hours:", h)
# print("Minutes:", m)

# h, m = convert_time(48)
# print("Hours:", h)
# print("Minutes:", m)
# # Output:
# # Hours: 2
# # Minutes: 15
# # Hours: 1
# # Minutes: 0
# # Hours: 4
# # Minutes: 5
# # Hours: 0
# # Minutes: 48

# # Q33
# def calculate_marks(mark_1, mark_2, mark_3):
#     total = mark_1 + mark_2 + mark_3
#     average = total / 3
#     return total, average

# tot, avg = calculate_marks(70, 80, 90)
# print("Total:", tot, "| Average:", avg)

# tot, avg = calculate_marks(45, 55, 65)
# print("Total:", tot, "| Average:", avg)

# tot, avg = calculate_marks(100, 90, 80)
# print("Total:", tot, "| Average:", avg)
# # Output:
# # Total: 240 | Average: 80.0
# # Total: 165 | Average: 55.0
# # Total: 270 | Average: 90.0

# # Q34
# def calculate_final_price(price, discount):
#     discount_amount = price * discount / 100
#     final_price = price - discount_amount
#     return discount_amount, final_price

# disc, final = calculate_final_price(1000, 10)
# print("Discount:", disc, "| Final Price:", final)

# disc, final = calculate_final_price(2500, 20)
# print("Discount:", disc, "| Final Price:", final)

# disc, final = calculate_final_price(800, 5)
# print("Discount:", disc, "| Final Price:", final)
# # Output:
# # Discount: 100.0 | Final Price: 900.0
# # Discount: 500.0 | Final Price: 2000.0
# # Discount: 40.0 | Final Price: 760.0


# # Section 2 — Default Arguments

# # Q35
# def calculate_ticket_price(number_of_tickets, price_per_ticket=200):
#     return number_of_tickets * price_per_ticket

# print("Total 1:", calculate_ticket_price(2))
# print("Total 2:", calculate_ticket_price(4))
# print("Total 3:", calculate_ticket_price(3, 250))
# print("Total 4:", calculate_ticket_price(5, 150))
# # Output:
# # Total 1: 400
# # Total 2: 800
# # Total 3: 750
# # Total 4: 750

# # Q36
# def calculate_salary(basic_salary, bonus=1500, deduction=500):
#     return basic_salary + bonus - deduction

# print("Salary 1:", calculate_salary(20000))
# print("Salary 2:", calculate_salary(25000, 3000))
# print("Salary 3:", calculate_salary(30000, 4000, 1000))
# # Output:
# # Salary 1: 21000
# # Salary 2: 27500
# # Salary 3: 33000


# # Section 3 — Keyword Arguments and Combining Arguments

# # Q37
# def display_profile(name, age, city, course):
#     print("--------- STUDENT PROFILE ---------")
#     print("Name   :", name)
#     print("Age    :", age)
#     print("City   :", city)
#     print("Course :", course)
#     print("-----------------------------------")

# display_profile(name="Riya", age=18, city="Ahmedabad", course="B.Tech")
# display_profile(course="BCA", city="Surat", name="Aman", age=20)
# display_profile(age=19, name="Neha", course="B.Sc", city="Vadodara")
# # Output:
# # --------- STUDENT PROFILE ---------
# # Name   : Riya
# # Age    : 18
# # City   : Ahmedabad
# # Course : B.Tech
# # -----------------------------------
# # --------- STUDENT PROFILE ---------
# # Name   : Aman
# # Age    : 20
# # City   : Surat
# # Course : BCA
# # -----------------------------------
# # --------- STUDENT PROFILE ---------
# # Name   : Neha
# # Age    : 19
# # City   : Vadodara
# # Course : B.Sc
# # -----------------------------------

# # Q38
# def recharge_details(customer_name, amount, validity=28, data_per_day=1.5):
#     print("Customer:", customer_name)
#     print("Amount:", amount)
#     print("Validity:", validity, "days")
#     print("Data per day:", data_per_day, "GB")
#     print()

# recharge_details("Rohan", 299)
# recharge_details("Priya", 399, 56)
# recharge_details("Aman", 199, data_per_day=2.0)
# recharge_details(data_per_day=3.0, amount=599, validity=84, customer_name="Neha")
# # Output:
# # Customer: Rohan
# # Amount: 299
# # Validity: 28 days
# # Data per day: 1.5 GB
# #
# # Customer: Priya
# # Amount: 399
# # Validity: 56 days
# # Data per day: 1.5 GB
# #
# # Customer: Aman
# # Amount: 199
# # Validity: 28 days
# # Data per day: 2.0 GB
# #
# # Customer: Neha
# # Amount: 599
# # Validity: 84 days
# # Data per day: 3.0 GB

# # Q39
# def create_order(item_name, quantity, price_per_item=100, delivery_charge=40):
#     item_cost = quantity * price_per_item
#     final_amount = item_cost + delivery_charge
#     return item_cost, final_amount

# cost, final = create_order("Pen", 5)
# print("Pen -> Item Cost:", cost, "| Final Amount:", final)

# cost, final = create_order("Book", 2, price_per_item=150)
# print("Book -> Item Cost:", cost, "| Final Amount:", final)

# cost, final = create_order("Bag", 1, 800, 60)
# print("Bag -> Item Cost:", cost, "| Final Amount:", final)

# cost, final = create_order("Bottle", 3, delivery_charge=30, price_per_item=120)
# print("Bottle -> Item Cost:", cost, "| Final Amount:", final)
# # Output:
# # Pen -> Item Cost: 500 | Final Amount: 540
# # Book -> Item Cost: 300 | Final Amount: 340
# # Bag -> Item Cost: 800 | Final Amount: 860
# # Bottle -> Item Cost: 360 | Final Amount: 390

# # Q40
# def calculate_course_fee(course_name, base_fee, discount=10, registration_charge=500):
#     discount_amount = base_fee * discount / 100
#     fee_after_discount = base_fee - discount_amount
#     final_payable_fee = fee_after_discount + registration_charge
#     return discount_amount, final_payable_fee

# disc, fee = calculate_course_fee("Python", 10000)
# print("Python -> Discount:", disc, "| Payable Fee:", fee)

# disc, fee = calculate_course_fee("Java", 15000, discount=20)
# print("Java -> Discount:", disc, "| Payable Fee:", fee)

# disc, fee = calculate_course_fee("Web Development", 20000, discount=15, registration_charge=1000)
# print("Web Development -> Discount:", disc, "| Payable Fee:", fee)

# disc, fee = calculate_course_fee("Data Science", 25000, registration_charge=1500, discount=25)
# print("Data Science -> Discount:", disc, "| Payable Fee:", fee)
# # Output:
# # Python -> Discount: 1000.0 | Payable Fee: 9500.0
# # Java -> Discount: 3000.0 | Payable Fee: 12500.0
# # Web Development -> Discount: 3000.0 | Payable Fee: 18000.0
# # Data Science -> Discount: 6250.0 | Payable Fee: 20250.0