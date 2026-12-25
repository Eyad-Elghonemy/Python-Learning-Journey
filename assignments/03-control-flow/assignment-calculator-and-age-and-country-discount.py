

#num1 =int(input("type first number").strip())
#num2 =int(input("type second number").strip())
#operation = input("write the operation").strip()

#if operation == "+" :
#    print(num1 + num2)

#elif operation == "-" :
#    print(num1 - num2)

#elif operation == "/" :
#    print(num1 / num2)

#elif operation == "*" :
#    print(num1 * num2)

#elif operation == "%" :
#    print(num1 % num2)

################################################

#age =int(input("please inter your age...."))

#if age > 16 :
#    print("this app is suitable for you!!")

#else :
#    print("sorry,this app isnot suitable for you")

################################################

#age = int(input("what\'s your age ??"))

#print(type(age))

#months = age*12
#weeks = months*4
#days = weeks*7
#hours = days*24
#mins = hours*60
#secs = mins*60

#unit = input("please choose your age unit : [months, weeks, days, hours, minitues, seconds]").strip().lower()

#if unit == "months":
#    unit2=input("you choosed unit (MONTHS), confirm? Y,N").strip().capitalize()
    
#    if unit2 == "Y" :
#        print(f"your age is {months:,} months")

 #   elif unit2 == "N" :
#        print("ok back and change unit !!") 

#    else :
#        print("fuck you foccus in your keyboards !!")

#elif unit == "weeks" or unit == "week":
#    unit2=input("you choosed unit (WEEKS), confirm? Y,N").strip().capitalize()
    
  #  if unit2 == "Y" :
 #       print(f"your age is {weeks:,} months")

#    elif unit2 == "N" :
#        print("ok back and change unit !!") 

#    else :
#        print("fuck you foccus in your keyboards !!")

#elif unit == "days" or unit == "day" :
#    unit2=input("you choosed unit (DAYS), confirm? Y,N").strip().capitalize()
    
#    if unit2 == "Y" :
#        print(f"your age is {days:,} months")

#    elif unit2 == "N" :
#        print("ok back and change unit !!") 

#    else :
#        print("fuck you foccus in your keyboards !!")

#elif unit == "hours" or unit == "hour" :
#    unit2=input("you choosed unit (HOURS), confirm? Y,N").strip().capitalize()
    
#    if unit2 == "Y" :
#        print(f"your age is {hours:,} months")

#    elif unit2 == "N" :
#        print("ok back and change unit !!") 

#    else :
#        print("fuck you foccus in your keyboards !!")

#elif unit == "minitues" or unit == "mins" or unit == "min":
 #   unit2=input("you choosed unit (MINITUES), confirm? Y,N").strip().capitalize()
    
 #   if unit2 == "Y" :
 #       print(f"your age is {mins:,} months")

 #   elif unit2 == "N" :
 #       print("ok back and change unit !!") 

 #   else :
 #       print("fuck you foccus in your keyboards !!")

#elif unit == "seconds" or unit == "secs" or unit == "sec":
#    unit2=input("you choosed unit (SECONDS), confirm? Y,N").strip().capitalize()
    
#    if unit2 == "Y" :
#        print(f"your age is {secs:,} months")

 #   elif unit2 == "N" :
 #       print("ok back and change unit !!") 

 #   else :
 #       print("fuck you foccus in your keyboards !!")


#if 100>age>10 :
#    print("your age is on service !!")

#else :
#    print("your age is out of service !!")      

################################################################

country = ["Egypt", "Palestine","Syria", "Yemen", "Ksa", "Usa", "Bahrain","England"]

price = 1000

usercountry = input("what's your country ??").capitalize()

countreiesdiscount = 70

if usercountry in country :
  print(f"congratulations!!, you have a discount, your price is {countreiesdiscount}")
  
else :
  print(f"your price is {price}")