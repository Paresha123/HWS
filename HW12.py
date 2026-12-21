# 1. დაწერეთ ტრანზაქციის ფუნქცია, რომელსაც გადაეცემა ატრიბუტად ბალანსი და გადასახდელი თანხა, დაუწერეთ დეკორატორი, 
# რომელიც საკომისიოს ჩამოაჭრის 1 ლარს და თუ საკმარისი თანხა არ იქნება ანგარიშზე დაუბრუნეთ შეცდომის ტექსტი

def transaction(func):
    def wrapper(balance, price):
        if balance < price + 1:
            return "Not enough money"

        return func(balance - 1, price)

    return wrapper

@transaction
def operation(balance, price):
    return balance - price

print(operation(100, 99))
print(operation(45, 28))
print(operation(8, 12))