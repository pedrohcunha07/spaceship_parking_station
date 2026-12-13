# Space Parking Lot
## Parking lot register for Spaceships
### Project in Progress

This project turned out to be the final project for the CS50's course **CS50P Introduction to Programming with Python by Harvard University** through the **edX** website. Inspired by a regular parking lot system, but based on the Star Wars universe as something I enjoy a lot and really liked making.

This project demonstrates the use of Python's OOP Fundamentals, just as the basics like functions, conditionals, and exceptions cases. To CSV reading, writing and saving.

### Overview
This program allows you to register your spaceship, its name and model, based on a pre-existing dictionary of spaceship models, and if there's no dictionary, the program uses the default one. It uses a terminal/cli interaction based menu, so the user can choose the options given.

i.e: 
| Model | Price |
| :--- | :--- |
| `X-Wing` | 15.00 | -> Spaceship model | Spaceship price per hour parked at the station
| `Tie Fighter` | 15.0 |
| `Destroyer` | 300.59 |
| `Light Cruiser` | 200.00 |
| `Command Cruiser` | 300.00 |

### V1
This project started as a trial to create a program based on the **CS50P** course **Introduction to Programming with Python**, made after I learned about **EAFP/LBYL** on try/except cases.
The 1st version has a pre-existing dictionary with the ship model and its price, and functions to use as the menu on the main function, with some hard made conditional structure of if/else and exceptions.

### V2
The second version refactors the project with object-oriented programming. The parking system is now managed by the `ParkingStation` class instead of being implemented with separate functions and a global dictionary.

The main improvements are:

- **Class-based structure:** spaceship parking, release, display, persistence, and configuration are organized inside `ParkingStation`.
- **Custom configuration:** `ParkingStation` accepts a custom price sheet, a capacity limit, and a CSV file location. When these values are omitted, it uses the default spaceship prices, a capacity of 10, and `parking_lot.csv` beside the class file.
- **Parking capacity:** the system prevents new ships from being parked once the configured capacity is reached.
- **CSV persistence:** registered ships are loaded from `parking_lot.csv` at startup and saved to the file whenever a ship is parked or released. The CSV stores the ship name and model. Even when the user closes the program, the data on the CSV is still there.
- **Flexible parking duration:** when releasing a ship, the program requests the number of hours, validates the input, and calculates the final price using the selected ship model and price sheet.
- **Improved menu flow:** the V2 menu uses Python's `match/case` statement and colored terminal messages for status, errors, and system output.
- **Clearer validation:** ship models, parking capacity, ship names, parking duration, and invalid numeric options are checked and reported to the user.

The default model prices were expanded and adjusted compared with V1:

| Model | Price per hour |
| :--- | :--- |
| `X-Wing` | 10.00 |
| `Tie Fighter` | 15.00 |
| `Destroyer` | 300.59 |
| `Light Cruiser` | 200.00 |
| `Command Cruiser` | 300.00 |

## Project Structure

```text
├── parking_station_v1/
│   └── main.py             # 1st version of the project, using a pre-existing dictionary, functions and exceptions all on the sime file
├── parking_station_v2/
│   └── main.py             # 2nd version of the project, only displays the functions from the class and gets the user's inputs
│   └── ParkingStation.py   # Class used by main, where are all the necessary functions, calculations, and rules of the project
├── .gitignore           
└── README.md               # Project documentation
```

## How to install
1. Download the project or clone this repository
2. Open the project folder
3. runs the `main.py` file, of any version of the project
