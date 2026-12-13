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

            match options:
                case 0:
                    cprint("\nSistema encerrado. Até logo!", "white", "on_black", attrs=["bold"])
                    break

                case 1:
                    ship_name = str(input("\nQual o nome da nave? ")).strip().title()
                    ship_model = str(input("Qual o modelo da nave? ")).strip().title()
                    PS.park_ship(ship_name, ship_model)

                case 2:
                    ship_name = input("\nQual o nome da nave que irá sair? ").strip().title()
                    PS.release_ship(ship_name)
                    
                case 3:
                    PS.display_parking_lot()

        except ValueError as e:
            print(colored(f"\n{e}:", "red", attrs=["bold"]) + " Valor inválido\n")
            continue

if __name__ == "__main__":
    main()