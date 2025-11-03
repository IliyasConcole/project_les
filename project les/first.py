fruits = ["apple", "banana"]
fruits.append("cherry")
fruits.extend(["orange", "kiwi"])
fruits.insert(1, "pear")
print(fruits)

while True:
    if str(input("Вы хотите начать покупки? д\н")).lower()=="д":
        try:
            list =[input('введите что добавить:')]
            print(list)
        except ValueError:
            print("ты че урод!?")
    else:
        print('ты че урод!?')