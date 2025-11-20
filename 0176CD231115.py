Name:Riddhima Singh
Enrollment:0176CD231115
Batch:5
Batch Time:10:30AM
#Basic If–Else Problems:
"1. Write a program to check whether a number is positive, negative, or zero."

'''num=int(input("enter the number you want to check"))
if num<0:
    print(f"{num} is negative number")
elif num>0:
    print(f"{num} is positive number")
else:
    print(f"{num} is zero")'''

"2. Write a program to check whether a number is even or odd."

'''num=int(input("enter the number you want to check"))
if num%2==0:
    print(f"{num} is even number")
else:
    print(f"{num} is odd number")'''

"3. Write a program to check if a given year is a leap year or not."
'''year=int(input("enter a year: "))
if (year%400 == 0) or (year%4==0 and year%100!=0):
    print(f"{year} is a leap year")
else:
    print(f"{year} is a not leap year")'''

"4. Write a program to find the greatest of two numbers."
'''fnum=int(input("enter the first number"))
snum=int(input("enter the second number"))
if fnum>snum:
    print(f"{fnum} is greatest")
else:
    print(f"{snum} is greatest") '''

"5. Write a program to check whether a person is eligible to vote (age >= 18)."
'''age=int(input("enter age"))
if age>=18:
     print("you are eligible to vote")
else:
    print("you are not eligible to vote")'''

"6. Write a program to check whether a given character is a vowel or consonant."
'''vowel=['a','e','i','o','u']
char=input('enter the char you want to check')
if char in vowel:
    print(f"{char} is vowel")
else:
    print(f"{char} is consonant")'''

"7. Write a program to check if a number is divisible by 5."
'''num= int(input("Enter a number"))
if num%5 == 0:
    print("Divisible by 5")
else:
    print("not divisible by 5")'''

"8. Write a program to determine whether a given number is a single-digit, two-digit, or more than two-digitnumber."
'''num=int(input("enter the number you want to check"))
if -9 <=num<= 9:
    print("Single-digit number")
elif -99 <=num<= 99:
    print("Two-digit number")
else:
    print("More than two-digit number")'''

"9. Write a program to check whether a student has passed or failed (passing marks = 40)."
'''marks=int(input("Enter student marks"))
if marks>=40:
    print(" you passed")
else:
    print(" you did not pass")'''
"10. Write a program to find whether the entered number is a multiple of both 3 and 7."
'''num=int(input("enter the number"))
if num%3==0 and num%7==0:
    print(f"{num} is divisible by 3 and 7")
else:
    print("not divisible")'''

#nested and ladder if
"1. Write a program to find the greatest among three numbers."
'''a = int(input("enter a number"))
b = int(input("enter seconfd number"))
c = int(input("enter third number"))

if a >= b and a >= c:
    print(f"{a} is greatest")
elif b >= a and b >= c:
    print(f"{b} is greatest")
else:
    print(f"{c} is greatest")'''

"2. Write a program to classify a person based on age: Child (<13), Teenager (13-19), Adult (20-59), Senior (60+)."
'''age = int(input("Enter your age:"))          
if age < 13:
    print("You are a child")
elif 13 <= age <= 19:
    print("You are a teenager")
elif 20 <= age <= 59:
    print("You are an adult")
else:
    print("You are a senior citizen")'''

'''3. Write a program to assign grades based on marks:
90-100: A,
75-89: B,
50-74: C,
35-49: D,
<35: Fail
marks = int(input("enter the marks"))
if 90 <= marks <= 100:
    print("grade: A")
elif 75 <= marks <= 89:
    print("grade: B")
elif 50 <= marks <= 74:
    print("grade: C")
elif 35 <= marks <= 49:
    print("grade: D")
elif 0 <= marks < 35:
    print("grade: fail")
else:
    print("invalid marks")'''

"4. Write a program to check the type of triangle (equilateral, isosceles, or scalene) based on sides."
'''fside = int(input("enter first side"))
sside = int(input("enter second side"))
tside = int(input("enter third side"))
if fside == sside == tside:
    print("Equilateral triangle")
elif fside == sside or sside == tside or fside == tside:
    print("Isosceles triangle")
else:
    print("Scalene triangle")'''

"5. Write a program to check if a character is uppercase, lowercase, digit, or special symbol."
'''ch = input("enter a charecter")
if ch.isupper():
    print("Uppercase letter")
elif ch.islower():
    print("Lowercase letter")
elif ch.isdigit():
    print("Digit")
else:
    print("Special symbol")'''

'''6. Write a program to calculate electricity bill based on units:

Up to 100 units: ₹5 per unit,
101–200 units: ₹7 per unit,
Above 200 units: ₹10 per unit.
units = int(input("Enter the number of units consumed: "))
if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = (100 * 5) + ((units - 100) * 7)
else:
    bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)
print(f"Total electricity bill for {units} units is: ₹{bill}")'''

"7. Write a program to determine the largest of four numbers using nested if."
'''a=int(input("enter 1st no"))
b=int(input("enter 2nd no"))
c=int(input("enter 3rd no"))
d=int(input("enter 4th no"))
if a>b:
    if a>c:
        if a>d:
            print(f"{a} is greatest")
        else:
            print(f"{d} is greatest")
    else:
        if c>d:
            print(f"{c} is greatest")
        else:
            print(f"{d} is greatest")
else:
    if b>c:
        if b>d:
            print(f"{b} is greatest")
        else:
            print(f"{d} is greatest")
    else:
        if c > d:
            print(f"{c} is greatest")
        else:
             print(f"{d} is greatest")'''

"8. Write a program to check if a given year is a century year and also a leap year."
'''year = int(input("Enter a year: "))
if year % 100 == 0 and((year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)):
    print(f"{year} is a century year and also a leap year.")
else:
    print(f"{year} is not a century year and aslo a leap year.")'''

'''9. Write a program to classify BMI value: Underweight (<18.5), Normal (18.5-24.9), Overweight (25-29.9),
Obese (30+).
weight = float(input("Enter your weight in kg:"))
height = float(input("Enter your height in meters:"))
bmi = weight / (height ** 2)
print("Your BMI is:", round(bmi, 2))
if bmi < 18.5:
    print("Underweight")
elif bmi < 25:
    print("Normal")
elif bmi < 30:
    print("Overweight")
else:
    print("Obese")'''

'''10. Write a program to display the smallest number among three using nested if.
a=int(input("enter 1st no"))
b=int(input("enter 2nd no"))
c=int(input("enter 3rd no"))
if a < b:
    if a < c:
        print(f"{a} is smallest")
    else:
        print(f"{c} is smallest")
else:
    if b < c:
       print(f"{b} is smallest")
    else:
        print(f"{c} is smallest")'''

#For Loop Problems:

'''1. Write a program using a for loop to print all Armstrong numbers between 100 and 999. (Armstrong number:
sum of cubes of digits equals the number itself. Example: 153 => 13+53+33 = 153).
for num in range(100, 1000):
    hunds = num // 100
    tens = (num // 10) % 10
    ones = num % 10
    sumcube = hunds**3 + tens**3 + ones**3
    if num == sumcube:
        print(num)'''

"2. Write a program to generate and display the first n prime numbers using a for loop."
'''n = int(input("Enter the number of prime numbers to display: "))
count = 0
for num in range(2,1000):  
    is_prime = True
    for i in range(2, int(num**0.5) + 1):  
        if num % i == 0:
            is_prime = False 
            break  
    if is_prime:
        print(num, end=' ')
        count += 1  
    if count == n:
        break'''

"3. Write a program to display all numbers from 1 to 500 that are divisible by 3, but the sum of their digits"
"should not exceed 10."
'''for num in range(1, 501):  
    if num % 3 == 0:
         temp = num
         digit_sum = 0
         while temp > 0:
             digit_sum += temp % 10
             temp //= 10
        
         if digit_sum <= 10:  
             print(num)'''

'''4. Write a program using a for loop to print a pyramid of stars (*) of height n. Example for n=4:

*
***
*****
******* '''
'''height = int(input("Enter the height of the pyramid:"))

for i in range(height):
    stars = 2 * i + 1
    spaces = height - i - 1
    print(' ' * spaces + '*' * stars)'''

'''5. Write a program to accept a string and check whether it is a pangram (contains all 26 alphabets at least once)
using a for loop.
text = input("Enter a string: ").lower()
alphabet = "abcdefghijklmnopqrstuvwxyz"
is_pangram = True
for letter in alphabet:
    if letter not in text:
        is_pangram = False
        break
if is_pangram:
    print("The string is a pangram.")
else:
    print("The string is NOT a pangram.")'''

'''6. Write a program using a for loop to print all twin primes between 1 and 100. (Twin primes: pairs of prime
numbers with a difference of 2, e.g., (3,5), (11,13)).
for num in range(2, 100):
    is_prime1 = True
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            is_prime1 = False
            break
    is_prime2 = True
    for j in range(2, int((num + 2)**0.5) + 1):
        if (num + 2) % j == 0:
            is_prime2 = False
            break
    if is_prime1 and is_prime2:
        print(f"({num}, {num + 2})")'''

'''7. Write a program that accepts a number from the user and prints whether it is a Harshad number (number
divisible by the sum of its digits) using a for loop.
num = int(input("enter a number:"))
numo=num
digit_sum = 0
while num > 0:
     digit = num % 10        
     digit_sum += digit      
     num = num // 10
if numo % digit_sum == 0:
    print(f"{numo} is a harshad number.")
else:
    print(f"{numo} is not a harshad number.")'''

'''8. Write a program to generate Pascal’s Triangle up to n rows using a for loop.
n = int(input("Enter number of rows: "))

for i in range(n):  
    print(' ' * (n - i), end='')  
    num = 1  
    for j in range(i + 1):  
        print(num, end=' ')
        num = num * (i - j) // (j + 1)  

    print()'''

'''9. Write a program using a for loop to display the sum of the series:
12 + 22 + 32 + ... + n2
n = int(input("Enter the value of n: "))
total_sum = 0
for i in range(1, n+1):
    total_sum += i**2  
print(f"The sum of squares from 1 to {n} is: {total_sum}")'''

'''10. Write a program that accepts a number from the user and prints whether it is a Strong number (sum of
factorials of digits = number itself) using a for loop. Example: 145 => 1! + 4! + 5! = 145.
num = int(input("Enter a number: "))
original = num
sum_factorials = 0
while num > 0:
    digit = num % 10
    factorial = 1
    for i in range(1, digit + 1):
        factorial *= i
    sum_factorials += factorial
    num //= 10
if sum_factorials == original:
    print(f"{original} is a strong number.")
else:
    print(f"{original} is not a strong number.")'''

#While loop:
'''11. Write a program using a while loop to find the reverse of a number and check if the reversed number is
prime. Example: Input = 73 → Reverse = 37 → Prime.
num = int(input("Enter a number: "))
reverse = 0
temp = num
while temp > 0:
    digit = temp % 10          
    reverse = reverse * 10 + digit  
    temp //= 10
print(f"Reversed number: {reverse}")
if reverse <= 1:
    print(f"{reverse} is not a prime number.")
else:
    is_prime = True
    for i in range(2, int(reverse ** 0.5) + 1):
        if reverse % i == 0:
            is_prime = False
            break
    if is_prime:
        print(f"{reverse} is a prime number.")
    else:
        print(f"{reverse} is not a prime number.")'''

'''12. Write a program that continues to accept numbers from the user until the sum of digits of all numbers
entered becomes greater than 100.
total_sum = 0
while total_sum <= 100:
    num = input("Enter a number: ")
    current_sum = 0
    for digit in num:
        current_sum += int(digit)
    total_sum += current_sum
    print(f"Sum of digits of this input: {current_sum}")
    print(f"Current total sum of digits: {total_sum}")

print("Sum of digits exceeded 100. Program stopped.")'''

'''13. Write a program using a while loop to check whether a number is a Duck number (a number containing zero
but not starting with zero, e.g., 202, 1203).
num = int(input("Enter a number: "))
if num == 0:
    print(f"{num} is NOT a Duck number (it's zero).")
else:
    temp = num
    found_zero = False

    while temp > 0:
        digit = temp % 10
        if digit == 0:
            found_zero = True
            break
        temp //= 10

    if found_zero:
        print(f"{num} is a Duck number.")
    else:
        print(f"{num} is NOT a Duck number (no zero found).")'''

'''14. Write a program using a while loop to accept a number and check if it is a Happy number. (A number is
happy if repeatedly replacing it with the sum of squares of its digits eventually reaches 1). Example: 19 is a
happy number.
num = int(input("Enter a number: "))
seen = set()  
while num != 1 and num not in seen:
    seen.add(num)
    sum_squares = 0
    temp = num
    
    while temp > 0:
        digit = temp % 10
        sum_squares += digit ** 2
        temp //= 10
    
    num = sum_squares

if num == 1:
    print("Happy number!")
else:
    print("Not a happy number.")'''

'''15. Write a program using a while loop to find the largest prime factor of a given number.
num = int(input("Enter a number: "))
factor = 2
largest_factor = 1
temp = num
while temp > 1:
    if temp % factor == 0:
        largest_factor = factor
        temp //= factor  
    else:
        factor += 1
print(f"largest prime factor of {num} is {largest_factor}")'''

'''16. Write a program to repeatedly accept a string from the user until the string entered is a palindrome.
while True:
    s = input("Enter a string: ")
    if s == s[::-1]:
        print(f"'{s}' is a palindrome. Exiting.")
        break
    print(f"'{s}' is not a palindrome. Try again.")'''

'''17. Write a program using a while loop to compute the sum of digits of a number until the result becomes a
single-digit number (Digital root). Example: 9875 => 9+8+7+5=29 => 2+9=11 => 1+1=2. 
num = input("Enter a number: ")
while len(num) > 1:
    total = 0
    for digit in num:
        total += int(digit)
    num = str(total)
print(f"Digital root is {num}")'''

'''18. Write a program using a while loop to generate the Collatz sequence for a given number. (Rule: If n is even
=> n/2, if odd => 3n+1. Continue until n=1).
n = int(input("Enter a number: "))
print(n, end=' ')
while n != 1:
    if n % 2 == 0:  
        n = n // 2
    else:           
        n = 3 * n + 1
    print(n, end=' ')
print()'''

'''19. Write a program using a while loop to accept a number and check whether it is a Kaprekar number.
(Kaprekar number: if square of the number can be split into two parts whose sum equals the number.
Example: 452=2025 => 20+25=45).

num = int(input("Enter a number: "))
square = str(num ** 2)
length = len(str(num))
right = int(square[-length:]) if square[-length:] else 0
left = int(square[:-length]) if square[:-length] else 0

if left + right == num:
    print(f"{num} is a Kaprekar number.")
else:
    print(f"{num} is not a Kaprekar number.")'''

''' 20. Write a program to simulate an ATM machine using a while loop where a user can:
• Check balance
• Deposit money
• Withdraw money (only if balance is sufficient)
• Exit
Continue until the user chooses to exit.

balance = 0
while True:
    print("\n1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    choice = input("Choose (1-4): ")
    if choice == '1':
        print("Balance:", balance)
    elif choice == '2':
        amount = int(input("Deposit amount: "))
        if amount > 0:
            balance += amount
            print(amount, "deposited.")
        else:
            print("Enter positive amount.")
    elif choice == '3':
        amount = int(input("Withdraw amount: "))
        if amount > 0 and amount <= balance:
            balance -= amount
            print(amount, "withdrawn.")
        else:
            print("Invalid amount or insufficient balance.")
    elif choice == '4':
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")'''








