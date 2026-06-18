import numpy as np
from read_data import read_planets, read_rockets, rocket_datas, planet_datas
from stage_one import escape_velocity

def calc_time_to_escape(acceleration, vsc):
    return int(vsc / acceleration)

def calc_distance(diameter, acceleration, t):
    v = 0
    d0 = v * t + (acceleration* (t*t))/2
    d1 = (diameter/2) + d0
    return int(d0), int(d1)



if __name__ == "__main__":

    planets = read_planets()
    planet_data, earth_mass = planet_datas(planets)
    while True:
        try:

            rockets = read_rockets()

            engine, acc_per_engine = rocket_datas(rockets)
            break
        except ValueError as e:
            print(f"Error reading the file: {e}. Please check the file format and try again.")
            continue
    acceleration = np.float64(engine) * np.float64(acc_per_engine)


    

    for planet, data in planet_data.items():
        if 'Earths' in data['mass']:
            data['mass'] = np.float64(data['mass'].split()[0])* earth_mass
        else:
            data['mass'] = earth_mass
        v_esc = escape_velocity(data['mass'], data['diameter'])
        t = calc_time_to_escape(acceleration, v_esc)
        d0, d1 = calc_distance( data['diameter'],acceleration, t)
        print(f"{planet}:")
        print(f"Time to escape gravity: {t} seconds")
        print(f"Distance traveled during escape: {d0} meters")
        print(f"Distance from the center of the planet at escape: {d1} meters")
        print(" ")