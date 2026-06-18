import numpy as np

from read_data import read_planets, planet_datas

def escape_velocity(mass, diameter):
    return round(np.sqrt(2*G*mass/(diameter/2)),2)

def mass_in_kg(mass,earth_mass):
    if 'Earths' in mass:
        return np.float64(mass.split()[0])* earth_mass
    else:
        return earth_mass

G = np.float64(6.67e-11)
earth_mass = None

if __name__ == "__main__":
    planets = read_planets()
    planet_data, earth_mass = planet_datas(planets)


    #print(f"Gravitational constant: {G} m^3 kg^-1 s^-2")
    # Am lasat aici inca din faza de debug
    #print(planet_data['Earth']['diameter'])
    #print(planet_data['Earth']['mass'])
    for planet, data in planet_data.items():
        # inafara de pamant, toate planetele au ca masa un numar care trebuie inmultita cu masa pamantului
        data['mass'] = mass_in_kg(data['mass'], earth_mass)
        # afisam datele fiecarei planete
        print(f"{planet}: {data['diameter']}, {data['mass']}")
        # formula din pdf
        v_esc = escape_velocity(data['mass'], data['diameter'])
        
        # afisam rezultatele si in m/s si in km/s
        print(f"Escape velocity: {v_esc} m/s or {round((v_esc/1000),2)} km/s")
        print(" ")
        
