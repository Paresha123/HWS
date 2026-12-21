#filter() ფუნქციის გამოყენებით გაფილტრეთ და გამოიტანეთ პროდუქტები, რომლის ფასი ნაკლებია 100-ზე;
#map() ფუნქციის გამოყენებით გამოიტანეთ ყველა პროდუქტის სახელი და ფასი
#sorted() ფუნქციის გამოყენებით დაასორტირეთ პროდუქტების სია ფასის მიხედვით
#reduce() ფუნქციის გამოყენებით გამოიტანეთ ყველა პროდუქტის ფასების ჯამი



products = [
    {"name": "Laptop", "price": 1200},
    {"name": "Mouse", "price": 15},
    {"name": "Keyboard", "price": 25},
    {"name": "Monitor", "price": 150},
    {"name": "Power", "price": 100},
    {"name": "Pad", "price": 10},
]


def fil(products):
    return products["price"] < 100
print(list(filter(fil,products)))

print("")


def mp(products):
    return products["name"],products["price"]
print(list(map(mp,products)))

print("")



def sor(products):
    return products["price"]
print(sorted(products, key=sor ))



print("")


from functools import reduce

def sum(total, product):
    return total + product["price"]
print(reduce(sum,products,0))
    