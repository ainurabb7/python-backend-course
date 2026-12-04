from datetime import datetime

name = input("Как вас зовут? ")
year = int(input("Ваш год рождения?"))
age = datetime.now().year - year
print("Привет", name + "!", "На конец года тебе исполнится", age, "лет.")
