
#Определяет наличие в переданной в качестве параметра строке подстроки 'zz'
def f1(s: str):
    if 'zz' in s:
        return True
    else:
        return False

#возвращает минимальное по модулю значение своих позиционных аргументов
def f2(*args):
    return min(abs(arg) for arg in args)

#генерирует первые n элементов последовательности заданной реккурентным соотношением 
#x_(k+2) = a*x_(k+1) + b*(x_(k))**2
#где первый член имеет значение 0, а второй 1
def f3(n:int, a: float, b: float):
    x_1 = 0
    x_2 = 1
    yield x_1
    if n == 1:
        return

    yield x_2
    if n == 2:
        return

    for _ in range(2,n):
        x_3 = a * x_2 + b * (x_1 ** 2)
        yield x_3
        x_1, x_2 = x_2, x_3


#возвращаемая функция определяющая есть ли в десятичной записи f цифра 3
def f4(f):
    def wrapper(*args):
        F = f(*args)
        if '3' in str(F):
            print("Результат содержит цифру 3")
        else:
            print("Результат не содержит цифру 3")
        return F
    return wrapper