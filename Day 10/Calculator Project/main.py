def add(n1, n2):
    return n1 + n2
def sub(n1 , n2):
    return n1 - n2
def prod(n1 , n2):
    return n1 * n2
def div(n1 , n2):
    if n2 == 0:
        print('Division by zero not possible')
        return
    else:
        return n1 / n2
ch = True
while ch:
    n1 = int(input("Enter first no. : "))
    opr = input("Choose operation ('+', '-','*','/')")
    n2 = int(input('Enter second no. : '))
    calculator = {
        "+": add(n1, n2),
        "-": sub(n1, n2),
        "*": prod(n1, n2),
        "/": div(n1, n2)
    }
    if opr == '+':
        print(f'Result = {calculator["+"]}')
    elif opr == '-':
        print(f'Result = {calculator["-"]}')
    elif opr == '*':
        print(f'Result = {calculator["*"]}')
    elif opr == '/':
        print(f'Result = {calculator["/"]}')
    else:
        print('Invalid operation')
    choice = input('Do you wish to continue [y/n] : ')
    if choice.lower() == 'n':
        ch = False
