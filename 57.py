salario_h = 0
salario_m = 0
contador = 0
while True:
    contador = contador + 1
    
    salario = float(input('Diga seu salário: '))
    sexo = input('Diga se seu sexo é h ou m: ')
    
    if sexo == 'h' and sexo == 'H':
        salario_h = salario_h + salario
        
    if sexo == 'm' and sexo == 'M':
        salario_m  = salario_m + salario
    sla = input('Quer continuar?')
    if sla == 'N'  or sla == 'n':
        break