#დაწერეთ პროგრამა, რომელიც:
#მომხმარებელს შეაყვანინებს ორ რიცხვს.
#ორივე მნიშვნელობას გადააქცევს float ტიპად.
#გამოთვლის პირველის მეორეზე გაყოფას.
#გამოიყენეთ try/except/else/finally.
#დაიჭირეთ:
#ValueError
#ZeroDivisionError
#ამოუცნობი ერორი
#თუ ყველაფერი წარმატებით შესრულდა, გამოტანეთ შედეგი
#ყოველთვის დაიბეჭდოს: "პროგრამა დასრულდა"




try:
    num1 = float(input("Enter 1st number: "))
    num2 = float(input("Enter 2nd number: "))
    result = num1 / num2
except ValueError:
    print("you must enter only numbers! ")
except ZeroDivisionError:
    print("you cant divide on zero!")
except:
    print("Unknown error! Try again!")
else:
    print(result)
finally:
    print("Program finished")