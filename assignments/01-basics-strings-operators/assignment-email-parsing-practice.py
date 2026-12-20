fname = input("what\'s your first name ?").strip().capitalize()
sname = input("what\'s your second name ?").strip().capitalize()

print(f"hello {fname} {sname:.1}")

print("="*50)

email = input("what\'s your email ?").strip().lower()

name = email[:email.index("@")]
service = email[email.index("@")+1:email.index(".")].lower()
domain = email[email.index(".")+1:].lower()

print(f"your name is {name}")
print(f"your service provider is {service}")
print(f"top leve domain is {domain}")

print("="*50)