import csv
from pathlib import Path
from termcolor import colored, cprint

DEFAULT_PRICES = {
    "X-Wing": 10.0,
    "Falcon": 50.80,
    "Tie Fighter": 15.0,
    "Destroyer": 300.59,
    "Light Cruiser": 200.00,
    "Command Cruiser": 300.00
}

class ParkingStation:
    def __init__(
            self, 
            price_sheet: dict[str, float] | None = None, 
            capacity: None | int = 10, 
            csv_file_name: str | Path | None = None
            ):
        
        
        # If price_sheet is None, initialize it as an empty dictionary
        self.price_sheet = price_sheet.copy() if price_sheet is not None else DEFAULT_PRICES.copy()
        
        # If capacity is None, initialize it as 0
        self.capacity = 0 if capacity is None else capacity   

        # If csv_file_name is None or an empty string (i.e., "" after .strip()), set it to the default file_name
        if csv_file_name is None or (
            isinstance(csv_file_name, str) and not csv_file_name.strip()
            ):
            self.csv_file_name = Path(__file__).with_name("parking_lot.csv")

        else:
            self.csv_file_name = Path(csv_file_name)
                            
        self.parking_lot: dict[str, str] = {}   

        self.headers = ["Ship Name", "Ship Model"]  # Headers for the CSV file                          

        self.load_from_csv()

    def load_from_csv(self) -> None:
        """
        Load the parking lot data from the csv for reading. If the file does not exist, create it when saving. 
        """
        try:
            with open(self.csv_file_name, "r") as read_file:
                reader = csv.reader(read_file)
                for row in reader:
                    if row and row != self.headers:
                        ship_name, ship_model = row
                        self.parking_lot[ship_name] = ship_model
        except FileNotFoundError:
            pass

    def save_to_csv(self) -> None:
        """
        Save the parking lot data to the csv. If the file does not exist, create it.
        """
        with open(self.csv_file_name, "w", newline="") as write_file:
            writer = csv.writer(write_file)
            writer.writerow(self.headers)
            for ship_name, ship_model in self.parking_lot.items():
                writer.writerow([ship_name, ship_model])


    def park_ship(self, ship_name: str, ship_model: str) -> None:
        """
        Park a ship in the parking lot. If the parking lot is full, print an error message.
        """
        if len(self.parking_lot) >= self.capacity:
            print(colored("\nERRO:", "red", attrs="bold") + " O pátio está cheio. Não é possível estacionar mais naves\n")
            return

        try:
            # Checks if the ship model exists in the price sheet.
            self.price_sheet[ship_model]

            # Add the ship name and model to the parking lot dictionary.
            self.parking_lot[ship_name] = ship_model
            self.save_to_csv()

            cprint(f"\nNave {ship_name} adicionada ao pátio com sucesso!\n", "blue")

        except KeyError:
            # If the ship model does not exist, print an error message.
            print(colored("\nERRO:", "red", attrs=["bold"]) + f" O modelo de nave {ship_model} não é aceito.\n")



    def release_ship(self, ship_name: str) -> float:
        """
        Release a ship from the parking lot and calculate the price based on the time it stayied in
        """
        price = 0
        time = get_valid_hours()

        try:
            release_ship_model = self.parking_lot[ship_name]
            price = time * self.price_sheet[release_ship_model]
            release_ship_model = self.parking_lot.pop(ship_name)
            self.save_to_csv()

            return f"\nO preço a ser pago pela nave {ship_name} é: $${price:,.2f}"
        
        except KeyError:
            print(colored("\nERRO:", "red", attrs=["bold"]) + " Nave não se encontra no sistema.\n")
        except ValueError:
            print(colored("\nERRO:", "red", attrs=["bold"]) + " Valor inválido.\n")

        

    def display_parking_lot(self) -> None:
        """Display the ships currently in the parking lot"""
        if not self.parking_lot:
            print('\nO pátio está vazio.')
            return

        print("="*12,colored("\nNAVES NO PÁTIO", "green", attrs=["bold"]),"="*12)
        for ship_name, ship_model in self.parking_lot.items():
            print(f'Nave: {ship_name} | Modelo: {ship_model}')
        print("="*40)

def get_valid_hours() -> float:
    """
    Get a valid number of hours from the user. Don't accept numbers less than or equal to zero.
    If the number is greater than zero but less than one, covert it to minutes.
    Return the number of hoours as a float.
    """
    while True:
        try:
            time = float(input("\nQuanto tempo (em horas) ficou no pátio? ").strip())
            if time <= 0:
                print(colored("\nERRO:", "red", attrs=["bold"]) + " O tempo deve ser maior que zero.\n")
                continue
            return time
        
        except ValueError:
            print(colored("\nERRO:", "red", attrs=["bold"]) + "Por favor, digite um número inteiro válido.\n")
