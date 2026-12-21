# 2. შექმენით დეკორატორი count_calls, რომელიც დაითვლის რამდენჯერ გამოიძახეს ფუნქცია

def count_calls(func):
    def wrapper(*args, **kwargs):
        wrapper.count += 1
        return func(*args, **kwargs)
    
    wrapper.count = 0
    return wrapper

@count_calls
def calls():
    print("called")

calls()
calls()

print(f" count of total calls: {calls.count}")