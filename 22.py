ano = int(input('Digite o ano que você nasceu:'))
idade =  2026 - ano
falta = 18- idade
if idade > 18:
    print(f'pode se alistar, já passaram {falta} anos do alistamento')
else:
    print(f'Não pode se alistar, falta {falta} anos para o alistamento')
