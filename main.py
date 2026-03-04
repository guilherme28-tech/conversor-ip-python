def ip_para_binario(ip_decimal):
    
    try:
        partes = ip_decimal.split(".")

        if len(partes) != 4:
            return "IP invalido. O IP deve conter 4 partes."
        
        binario = []

        for parte in partes:
            numero = int(parte)

            if numero < 0 or numero > 255:
                return "IP invalido. Cada parte deve esta entre 0 e 255."
            
            binario.append(format(numero, '08b'))

        return ".".join(binario)
    
    except ValueError:
        return "Valor invalido. Use apenas numeros."
    
def ip_binario_para_decimal(ip_binario):
    
    try:
        partes = ip_binario.split(".")

        if len(partes) !=4:
            return "IP invalido. O IP deve conter 4 partes."
        
        decimal = []

        for parte in partes:
            if len(parte) != 8 or not all(bit in "01" for bit in parte):
                return "IP binario invalido. Cada parte deve ter 8 bits."
            
            decimal.append(str(int(parte, 2)))

        return ".".join(decimal)
    
    except ValueError:
        return "Valor invalido. Use apenas numeros."
    
def menu():
    from time import sleep
    while True:
        print("\n========= CONVERSOR DE IP ==========")
        print("1 - Converte IP decimal para binario")
        print("2 - Converter IP binario para decimal")
        print("3 - Sair")
        print("-=" * 18)

        opção = int(input("\nEscolha a opção: "))

        if opção == 1:
            ip = input("Digite o IP decimal: ")
            print("Resultado: ", ip_para_binario(ip))

        elif opção == 2:
            ip = input("Digite o IP binario: ")
            print("Resultado: ", ip_binario_para_decimal(ip))
        
        elif opção == 3:
            print("Encerrando.", end='', flush=True)
            sleep(0.75)
            print(".", end='', flush=True)
            sleep(0.75)
            print(".")
            sleep(0.25)
            break
        
        else:
            print("Valor invalido. Tente novamente.")

if __name__ == "__main__":
    menu()
        