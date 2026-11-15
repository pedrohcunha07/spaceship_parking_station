from termcolor import cprint, colored
from ParkingStation import ParkingStation

PS = ParkingStation()  # Create an instance of the ParkingStation class

def main():
    
    while True:
        cprint("Bem vindo(a) ao Sistema de Estacionamento de Naves!", "green", attrs=["bold", "underline"])
        try:
            print("""\nOPÇÕES:
                1. Estacionar Nave
                2. Liberar Nave
                3. Exibir Pátio
                0. Fechar Sistema""")

            options = int(input("Escolha uma opção: ").strip())

            if options == 0:
                cprint("\nSistema encerrado. Até logo!", "white", "on_black", attrs=["bold"])
                break

            if options == 1:
                ship_name = str(input("\nQual o nome da nave? ")).strip().title()
                ship_model = str(input("Qual o modelo da nave? ")).strip().title()
                PS.park_ship(ship_name, ship_model)
       
        except ValueError:
            print(colored("\nERRO:", "red", attrs=["bold"]) + " Valor inválido\n")
            continue

if __name__ == "__main__":
    main()