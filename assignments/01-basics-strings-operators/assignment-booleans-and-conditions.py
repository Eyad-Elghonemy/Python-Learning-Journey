print(bool("a"))
print(bool(1))
print(bool(True))
print(bool(["one"]))

print(bool())
print(bool({}))
print(bool([]))
print(bool(False))
print(bool(0))

print("="*50)

html = 80
css = 60 
js = 70 

print(html>50 and css > 50 and js > 50)
print(html>50 or css > 50 or js > 50)

print("="*50)

num_one = 10
num_two = 20
num = 20 

print(num>num_one or num>num_two)
print(num>num_one and num>num_two)

print("="*50)

num_one = 10
num_two = 20
result = num_one + num_two

print(result)
print(result**3)
print(result**3 % 26000)
print(result**3 % 26000 / 5)
print(type(str(result**3 % 26000 / 5)))

print("="*50)

name = input("what\'s your name?").strip().capitalize()
print(f"hello {name}, Happy to see you here")

print("="*50)

age = int(input("what\'s your age?").strip())

if age<=16 :
    print("Hello your age is under 16, some articles is not suitable for you")
else : 
    print(f"Hello Your Age Is {age}, All Articles Is Suitable For You")
    
    