# from colorama import Fore, Style, init
# init()

# print(Fore.RED + 'My Name is Sachin')
# print(Fore.GREEN + "My Name is Sachin")
# print(Fore.BLUE + "My Name is Sachin")
# print(Fore.YELLOW + "My Name is Sachin")
# print(Fore.MAGENTA + "My Name is Sachin")
# print(Fore.CYAN + "My Name is Sachin")
# print(Fore.WHITE + "My Name is Sachin")
# print(Fore.BLACK + "My Name is Sachin")



# # Reset color back to normal at the end
# print(Style.RESET_ALL)


# # Python f-string — same idea!
# name = "Sachin"
# print(f"Hello, {name}!")

# # Expressions inside f-strings
# age = 25
# print(f"In 5 years, you'll be {age + 5}")

# # Formatting numbers
# pi = 3.14159
# print(f"Pi is {pi:.2f}")        # Pi is 3.14

# # Calling functions inside
# print(f"Uppercase: {name.upper()}")   # Uppercase: SACHIN


# name = "sachin"
# surname = "prasad"

# fullName = f"{name.upper()} -> {surname}"

# print(fullName)

# test = None

# if test is None:
#     print("HEllo HEllo")
# else:
#     print("Hello World")


# list
# list = ["sachin","sameer"]
# print(list)
# list.append("atul")
# print(list)
# list.remove('atul')
# print(list)


# #dict
# dictl = {"name":"sachin","age":25,"city":"delhi"}
# print(dictl)
# dictl.update({"name":"sameer"})
# print(dictl)
# dictl.pop("age")
# print(dictl)



# #tuple
# tuples = ("sachin","sameer")
# print(tuples)
# print(tuples.count("sachin"))
# print(tuples.count("sameer"))


# fruits = ["apple","banana","cherry"]
# people = ["sachin","sameer","satu","Nitish"]



# for fruit in fruits:
#     print(fruit)

# for person in people:
#     print(person)

# for i,f in enumerate(fruits):
#     print(str(i) + " -> " + f)


# for i in range(len(fruits)):
#     print(i)




def allSum(list):
    sum = 0
    for i in list:
        sum += i
    return sum

print(allSum([1,2,3,4,5]))


def addTwo(a,b=10):
    return a+b

print(addTwo(10))
print(addTwo(20,50))

def twoSum(a:int,b:int) -> int:
    return a+b

def addString(a:str,b:str | None) -> str:
    return None

print(twoSum(10,20))
print(addString("sachin","prasad"))