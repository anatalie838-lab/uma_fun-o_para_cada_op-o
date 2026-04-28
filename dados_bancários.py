import os 

os.system("cls")

def mostrando_menu():
    print("\n===MENU===")
    print("1- ver saldo")
    print("2- Depositar")
    print("3- Sacar")
    print("5- Sair")
    
def ver_saldo(saldo):
    print(f"Seu saldo atual é: R${saldo:.2f}") 
    
def depositar(saldo): 
    valor = float(input("Digite o valor para depósito: R$:"))
    if valor > 0: 
        saldo += valor
        print("Depósito realizado com sucesso!")
    else: 
        print("Valor inválido!")
        return saldo 
def sacar(saldo):
    valor = float(input("Digite o valor para saque: R$ "))
    if valor <= 0:
        print("Valor inválido")
    elif valor > saldo:
        print("saldo insuficiente!")
    else: 
        saldo -= valor 
        print("Saque realizado com sucesso!")
        return saldo
def main():
    saldo = 0.0 
    opcao = 0 
    print ("Você está no banco da Amandona! Seja bem vindo ;)") 
    
    while opcao != 4: 
        mostrando_menu()
        opcao = int(input("Escolha uma opção: "))
        
        if opcao == 1:
            ver_saldo(saldo)
        elif opcao == 2: 
            saldo == depositar(saldo)
        elif opcao == 3:
            sacar == sacar(saldo)
        elif opcao == 4: 
            print("Encerrando por aqui. Obrigada!")
        else: 
            print("Opção inválida!")
                           