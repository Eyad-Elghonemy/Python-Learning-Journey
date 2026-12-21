# --------------------------------------
# -- assignments --
# -------------------------------------- 

a = "name ; eyad"
b="age : 19"
c= "country : egypt"

name= "osama"
age= 38
country= "egypt"

print(a)
print(b)
print(c)

print("Hello,my name is :{:s} and my age is : {:d} and i live in : {:s}".format(name,age,country))
print(type(name))
print(type(age))
print(type(country))

# "Hello 'Osama', How You Doing \ """ Your Age Is "38"" + And Your Country Is: Egypt

name= 'osama'
age= 38
country= "Egypt"

print(f'''"hello '{name}', How You Doing / """ Your Age is "{age}"" + And your country is : {country} ''')  

print("="*50)

print(f'''"hello '{name}', How You Doing /\n """ Your Age is "{age}"" +\n And your country is : {country} ''') 

print("="*50)

name= 'Elzero'

print(name[1])
print(name[2])
print(name[-1])

print("="*50)

print(name[1:4])
print(name[0:5:2])
print(name[-2::-2])

print("="*50)

name= "#@#@Elzero#@#@"

print(name.strip("#@"))

print("="*50)

num1="9"
num2="15"
num3="130"
num4="950"
num5="1500"

print(num1.zfill(4))
print(num2.zfill(4))
print(num3.zfill(4))
print(num4.zfill(4))
print(num5.zfill(4))

print("="*50)

name_one = "osama"
name_two = "osama_elzero"

print(name_one.rjust(20,"@"))
print(name_two.rjust(20,"@"))

print("="*50)

name_one= "OSamA"
name_two= "osaMA"

print(name_one.swapcase())
print(name_two.swapcase())

print("="*50)

msg = "I Love Python And Although Love Elzero Web School"

print(msg.count("Love"))

print("="*50)

name = "Elzero"

print(name.index("z"))

print("="*50)

msg = "I <3 Python And Although <3 Elzero Web School"

print(msg.replace("<3","love",1))
print(msg.replace("<3","love"))

print("="*50)

name = "Osama"
age = 38
country = "Egypt"

print(f"my name is {name}, and my age is {age}, and my country is {country}")

print("="*50)

n = 1+2j

print(n.imag)
print(n.real)

print("="*50)

num = 10 
print(f"{num: .10f}")

print("="*50)

num = 159.650
print(int(num))
print(type(int(num)))

print("="*50)

print(100-115)
print(50*30)
print(21%4)
print(110/11)
print(97//20)

print("="*50)

friends = ["Osama", "Ahmed", "Sayed", "Ali", "Mahmoud"]

print(friends[0])
print(friends.pop(0))

print(friends[-1])
print(friends.pop(-1))

print("="*50)

friends1 = ["Osama", "Ahmed", "Sayed", "Ali", "Mahmoud"]

print(friends1[::2])
print(friends1[1::2])

print("="*50)

print(friends1[1:4])
print(friends1[3:5])

print("="*50)

friends1[-2:] = ["elzero","elzero"]
print(friends1)

print("="*50)

friends = ["Osama", "Ahmed", "Sayed"]
friends.insert(0,"nasser")
print(friends)
friends.append("nasser")
print(friends)

print("="*50)

friends = ["nasser","osama","ahmed","sayed","salem"]

friends.remove("nasser")
friends.remove("osama")
friends.remove("salem")
print(friends)

print("="*50)

friends = ["ahmed","sayed"]
employees = ["samah","eman"]
school = ["ramy","shady"]

friends.extend(employees)
friends.extend(school)
print(friends)

friends.sort(reverse=False)
friends.sort(reverse=True)
print(friends)

print("="*50)

print(len(friends))

print("="*50)

technologies = ["Html", "CSS", "JS", "Python", ["Django", "Flask", "Web"]]

print(technologies[4][0])
print(technologies[4][-1])

print("="*50)

name = "osama" , 
print(name[0])
print(type(name))

print("="*50)

names = ("osama", "eyad", "azza")
new = list(names)
new[0] = "elzero"
print(new)
print(type(names))
print(len(names))

print("="*50)

nums=(1,2,3)
letters=("a","b","c")

x = nums + letters
print(x)
print(len(x))

my_tuple= (1,2,3,4)

print("="*50)

x , y ,_,z = my_tuple
print(x)
print(y)
print(z)

print("="*50)

my_list = [1, 2, 3, 3, 4, 5, 1]
unique_list= set([])

unique_list.update(my_list)
unique_list= list(unique_list)

print(unique_list)
print(type(unique_list))
print(unique_list[0:4])

print("="*50)

nums= {1,2,3}
letters = {"a","b","c"}
nums.update(letters)
print(nums | letters)
print(nums.union(letters))
print(nums)

print("="*50)

my_set = {1, 2, 3}
letters = {"a", "b", "c"}

print(my_set)
my_set.clear()
print(my_set)
my_set.add("a")
my_set.add("b")
print(my_set)
letters.remove("c")
my_set.update("c")
print(my_set)

print("="*50)

set_one = {1, 2, 3}
set_two = {1, 2, 3, 4, 5, 6}

print(set_one.issubset(set_two))

print("="*50)

x = {
  "one" : { 
    "name" : "html" , 
    "progress" : "90% " 
    },
    "two" : {
        "name" : "css",
        "progress" : "80%"
    },
    "three" : {
        "name" : "python" ,
        "progress" : "30%"
    },
    "four" : {
        "name" : "ai",
        "progress" : "20%"
    }
}

print(f"{x["one"]["name"]} progress is {x["one"]["progress"]}")
print(f"{x["two"]["name"]} progress is {x["two"]["progress"]}")
print(f"{x["three"]["name"]} progress is {x["three"]["progress"]}")
print(f"{x["four"]["name"]} progress is {x["four"]["progress"]}")

print("="*50)

