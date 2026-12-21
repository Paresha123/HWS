#3. დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება 3 რიცხვს, ჯერ შეამოწმეთ ეს რიცხვები არ უდრიდეს ერთმანეთს,
#თუ რომელიმე ორი ერთმანეთს უდრის, დაპრინტეთ რომ შეიყვანოს განსხვავებული რიცხვები. თუ რიცხვები განსხვავებულია, 
#იპოვეთ ყველაზე დიდი რიცხვი. არ გამოიყენოთ max ფუნქცია!

num1 = float(input("1st number: "))
num2 = float(input("2nd number: "))
num3 = float(input("3rd number: "))

if num1 == num2 and num2 == num3:
    print("All numbers are same,try different numbers. ")
elif num1 == num2: 
    print("First and second number are the same,try different numbers. ")
elif num1 == num3:
    print("First and third number are the same,try different numbers.  ")
elif num2 == num3:
    print("Second and third number are the same,try different numbers. ")
elif num1 > num2 and num1 > num3:
    print (f"Highest number is {num1}" )
elif num2 > num1 and num2 > num3:
    print (f"Highest number is {num2}")
elif num3 > num1 and num3 > num2:
    print (f"Highest number is {num3}")



    

