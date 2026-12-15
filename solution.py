def join_digits(a,b,c):
    if any(type(x) is not int or not 0 <= x <= 9 for x in (a,b,c)):
        raise ValueError('Ожидаются три цифры 0..9')
    return 100*a+10*b+c

def four_digits(n):
    if not 1000 <= abs(n) <= 9999:
        raise ValueError('Ожидается четырёхзначное число')
    return [int(x) for x in str(abs(n))]

def digit_product(n):
    result=1
    for digit in four_digits(n): result*=digit
    return result

def convert_meters(m):
    if m < 0: raise ValueError('Длина не может быть отрицательной')
    return m*100,m*10,m*1000,m/1609.344

def triangle_area(base,height):
    if base <= 0 or height <= 0: raise ValueError('Нужны положительные основание и высота')
    return base*height/2

def reverse_four(n):
    four_digits(n)
    return (-1 if n < 0 else 1)*int(str(abs(n))[::-1])

def run(task):
    if task==1: print(join_digits(int(input()),int(input()),int(input())))
    elif task==2: print(digit_product(int(input())))
    elif task==3:
        for label,value in zip(('cm','dm','mm','miles'),convert_meters(float(input()))):
            print(f'{label}: {value:.10g}')
    elif task==4: print(f'{triangle_area(float(input()),float(input())):.10g}')
    elif task==5: print(reverse_four(int(input())))
    else: raise ValueError('Номер задания 1..5')

if __name__ == '__main__':
    import argparse
    parser=argparse.ArgumentParser(description='Номер задания задаётся аргументом командной строки')
    parser.add_argument('task',type=int)
    args=parser.parse_args()
    try:
        run(args.task)
    except (ValueError, EOFError) as error:
        parser.exit(2, 'Ошибка ввода: '+str(error)+'\n')
