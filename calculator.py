work_status = True

def plus():
    first = int(input('Введите первое число: '))
    second = int(input('Введите второе число: '))
    res = first + second
    print(f'{first} + {second} = {res}')
    
    return res

def minus():
    first = int(input('Введите первое число: '))
    second = int(input('Введите второе число: '))
    res = first - second
    print(f'{first} - {second} = {res}')

    return res
        
def multiplus():
    first = int(input('Введите первое число: '))
    second = int(input('Введите второе число: '))
    res = first * second
    print(f'{first} * {second} = {res}')

    return res

def delenie():
    first = int(input('Введите первое число: '))
    second = int(input('Введите второе число: '))
    res = first / second
    print(f'{first} / {second} = {res}')

    return res
        
while work_status:
    print(f'Выберите действие:\n1.Плюс\n2.Минус\n3.Умножение\n4.Деление\n5.Выйти')
    while True:
        try:
            user_choice = int(input())
            if 1 <= user_choice <= 5:
                break
            else:
                print('Ошибка. Введите число от 1 до 5.')
        except ValueError:
            print('Ошибка. Введите число.')
    
    if user_choice == 1:
        plus()     
    elif user_choice == 2:
        minus()
    elif user_choice == 3:
        multiplus()
    elif user_choice == 4:
        delenie()        
    elif user_choice == 5:
        print('Выход...')
        work_status = False
    
            

