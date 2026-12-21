 #დაწერეთ კალკულატორის პროგრამა, რომელიც მომხმარებელს შეეკითხება ორ რიცხვს და არითმეტიკულ ოპერატორს,
#შესაბამისი ოპერატორის საფუძველზე გამოითვლის ამ ორი რიცხვის შედეგს.



operator = input("Choose operator (+ - * / ) :  ")
num1 = float(input("Choose 1st number:  "))
num2 = float(input("Choose 2nd number:  "))

if operator == "+": 
    result = num1 + num2
    print (f"Result is: {result}")
elif operator == "-": 
    result = num1 - num2
    print (f"Result is: {result}")
elif operator == "*": 
    result = num1 * num2
    print (f"Result is: {result}")
elif operator == "/": 
    result = num1 / num2
    print (f"Result is: {result}")
else:
    print("Invalid operation,choose the right operator.")

