
from func import f1, f2, f3,f4

def mission1():
    print("Задание 1")
    while True:
        s1 = input("Введите символьную строку: ")
        if s1.isalpha():
            break
        print("Error")
    print("Вывод f1: ", f1(s1))
def mission2():
    print("Задание 2")
    try:
        user_in = input("Введите числа для f2: ")
        user_arg = [int(x) for x in user_in.split()]
        print("Вывод f2: ", f2(*user_arg))
    except ValueError as er:
        print ("Error: ", er)

def mission3():
    print("Задание 3")
    try:
        n = int(input("Введите n: "))
        a = float(input("Введите a: "))
        b = float(input("Введиет b: "))
        print("Последовательность f3: ")
        for num, val in enumerate(f3(n,a,b)):
            print (f"Элемент последовательности x_{num} = {val}") 

    except ValueError as er:
        print ("Error: ", er)

@f4
def f5(s):
    return len(s)
                   
def mission4():
    print("Задание 4")
    string = input("Введите строку: ")
    print("Длина ", f5(string))

if __name__ == "__main__":
    mission1()
    mission2()
    mission3()
    mission4()