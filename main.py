import sys

data = input('Insira uma data (dd/mm/aaaa): ')

partes = data.split('/')

if len(partes) != 3:
    print('Data inválida')
    sys.exit()
    
try:
    dia = int(partes[0])
    mes = int(partes[1])
    ano = int(partes[2])
except ValueError:
    print('Data inválida')
    sys.exit()

valido = True 

# Verificação do mês
if mes < 1 or mes > 12:
    valido = False
    
# Verificação do mês de Fevereiro
elif mes == 2:
    # Conferindo se é um ano bissexto
    if (ano % 4) == 0 and (ano % 100) != 0 or (ano % 400) == 0:
        if dia <= 29 and dia > 0:
            valido = True
        else:
            valido = False
    else:
        if dia <= 28 and dia > 0:
            valido = True
        else:
            valido = False

# Meses com 31 dias
elif mes in [1, 3, 5, 7, 8, 10, 12]:
    if dia <= 31 and dia > 0:
        valido = True
    else:
        valido = False
    
# Meses com 30 dias
elif mes in [4, 6, 9, 11]:
    if dia <= 30 and dia > 0:
        valido = True
    else:
        valido = False

print('\n')
if valido:
    print(f'{data} é uma data válida.')
else:
    print(f'{data} é uma data inválida.')
