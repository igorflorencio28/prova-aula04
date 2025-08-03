# Início e fim do programa
numero1 = int(input('Digite o primeiro número: '))
numero2 = int(input('Digite o segundo número: '))

# Contador
contador = 0

# Soma dos pares
total_pares = 0

# Loop
for contador in range(numero1, numero2 + 1):

    print(f'\n{contador}ª número: {contador}')


    # Comando para definir os pares
    if (contador % 2 == 0):
        print(f'Este número é par.')
        total_pares += contador 

    else:
        print(f'Não há números pares no intervalo.')
    
print('\n---------------RESULTADO-----------------\n')    
print(f'Soma dos números pares: {total_pares}\n ')