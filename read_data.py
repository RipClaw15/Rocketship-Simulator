import numpy as np

# Cerem de la utilizator sa introduca un path catre fisierul Planetary_Data.txt

def read_planets(path=None):
    input_read = True
    while input_read:
        if path is None:
            path = input("Enter the path to the Planetary_Data.txt file: ")
        # Folosim un try except pentru a prinde exceptia FileNotFoundError in cazul in care utilizatorul introduce un path invalid
        try:
            with open(path, 'r') as file:
                planets = file.read().splitlines()
            
            
            file.close()
            # Daca path-ul e corect iesim din bucla while
            if not all(',' in line for line in planets if line.strip()):
                print("Wrong file format. Make sure you enter the Planetary_Data.txt file.")
                path = None
                continue

            return planets
        except ValueError as e:
            print(f"Error reading the file: {e}. Please check the file format and try again.")
            continue
        # Daca path-ul e invalid, cerem user-ul sa incearca din nou
        except FileNotFoundError as e:
            print(f"Enter a valid file path for the planets. Try again.")
            path = None

def read_rockets(path=None):
    
    while True:
        if path is None:
            path = input("Enter the path to the Rocket_Data.txt file: ")
        try:
            with open(path, 'r') as file:
                rockets = file.read().splitlines()

            
            return rockets
        except FileNotFoundError as e:
            print(f"Enter a valid file path for the rockets. Try again.")
            path = None

def read_solar(path=None):
    input_read = True
    while input_read:
        if path is None:
            path = input("Enter the path to the Solar_System.txt file: ")
        try:
            with open(path, 'r') as file:
                solar_system = file.read().splitlines()
            
            
            file.close()
            input_read = False
            return solar_system
        except FileNotFoundError as e:
            print(f"Enter a valid file path for the solar system. Try again.")
            path = None

def planet_datas(planets):
    planet_data = {}
    for planet in planets:
        name, data = planet.split(':')
        diameter, mass = data.split(',')
        _, diameter = diameter.split('=')
        _, mass = mass.split('=')
        # extragem masa pamantului, e singura linie care contine substringul kg
        if 'kg' in mass:
            mass = mass.replace("kg","").replace("^","**").strip()
            earth_mass = eval(mass)
        planet_data[name.strip()] = {
            'diameter': np.float64(diameter.split()[0]) * 1000, # convertim diametrul in metru deci inmultim cu 1000
            'mass': mass
        }
    return planet_data, earth_mass

def rocket_datas(rockets):
    
    _, engines = rockets[0].split(':')
    engines = np.float64(engines.strip())
    _, acceleration = rockets[1].split(':')
    
    acceleration = np.float64(acceleration.strip().split()[0])
    return engines,acceleration

def solar_datas(solar_system):
    solar_data = {}
    for planet in solar_system:
        name, data = planet.split(':')
        period, orbit_radius = data.split(',')
        _, period = period.split('=')
        _, orbit_radius = orbit_radius.split('=')
        solar_data[name.strip()] = {
            'period': np.float64(period.split()[0]),
            'orbit_radius': np.float64(orbit_radius.split()[0])
        }
    return solar_data