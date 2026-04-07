# 1. შექმენით მთელი რიცხვების მინიმუმ 5 ელემენტიანი სია, გამოთვალეთ ყველა რიცხვის ჯამი და საშუალო, არ გამოიყენოთ ჩაშენებული ფუნქციები!
numbers = [3, 7, 12, 5, 9]
total = 0
for num in numbers:
	total += num
average = total / len(numbers)
print("1. სია:", numbers)
print("ჯამი:", total)
print("საშუალო:", average)

# 2. მოცემულია სია ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1], დატოვეთ უნიკალური ელემენტები (არ გამოიყენოთ set)
lst = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]
unique_lst = []
for item in lst:
	if item not in unique_lst:
		unique_lst.append(item)
print("\n2. უნიკალური ელემენტები:", unique_lst)

# 3. დააგენერირეთ 20 ელემენტიანი რიცხვების სია -50 დან 50-მდე შემთხვევითი რიცხვებით, მეორე სია მხოლოდ ლუწი რიცხვებით (list comprehension)
import random
rand_list = [random.randint(-50, 50) for _ in range(20)]
even_list = [x for x in rand_list if x % 2 == 0]
print("\n3. შემთხვევითი სია:", rand_list)
print("მხოლოდ ლუწები:", even_list)

# 4. მომხმარებლის სახელების შეყვანა, long_names და short_names ლისტებში
long_names = []
short_names = []
stop_words = ["stop", "Stop", "exit", "Exit", "quit", "Quit"]
while True:
	name = input("შეიყვანეთ სახელი: ")
	name = name.strip()
	if name in stop_words:
		break
	if len(name) == 0:
		continue
	formatted = name[0].upper() + name[1:].lower() if len(name) > 1 else name.upper()
	if len(formatted) > 3:
		long_names.append(formatted)
	else:
		short_names.append(formatted)
print("\n4. გრძელი სახელები:", long_names)
print("მოკლე სახელები:", short_names)
