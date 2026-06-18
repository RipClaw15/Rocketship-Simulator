import numpy as np
from read_data import read_planets, read_rockets, rocket_datas, planet_datas, read_solar, solar_datas
from stage_one import escape_velocity,mass_in_kg
from stage_two import calc_time_to_escape, calc_distance

def calculate_orbit_radius_km(orbit_radius):
    # Convertim raza orbitei din AU in km
    return np.float64(orbit_radius * 149597870.7)

def calculate_two_planet_distance(orbit_radius1, orbit_radius2, angle1=0, angle2=0):
    if angle1 == angle2:
        return abs(orbit_radius1 - orbit_radius2)
    # Calculam distanta intre cele dou planete folosind regula cosinului
    return np.sqrt(orbit_radius1**2 + orbit_radius2**2 - 2 * orbit_radius1 * orbit_radius2 * np.cos(np.radians(angle2 - angle1)))

def calculate_d(distance, d0, radius1,radius2):
    #print(f"{distance} - {d0} - {d0} - {radius1} - {radius2}")
    return distance - d0 - d0 - radius1 - radius2

def calculate_cruise_time(d, v_esc_cruise):
    return d / (v_esc_cruise/1000)

def calculate_travel_time(t_acc, t_cruise):
    total = t_acc + t_cruise + t_acc
    return total

def calculate_escaping_cruise(starting, destination, planet_data, earth_mass):
    if starting == 'Earth':
        v_esc_start = escape_velocity(earth_mass, planet_data[starting]['diameter'])
    else:
        v_esc_start = escape_velocity(mass_in_kg(planet_data[starting]['mass'], earth_mass), planet_data[starting]['diameter'])

    if destination == 'Earth':
        v_esc_dest = escape_velocity(earth_mass, planet_data[destination]['diameter'])
    else:
        v_esc_dest = escape_velocity(mass_in_kg(planet_data[destination]['mass'], earth_mass), planet_data[destination]['diameter'])
    return max(v_esc_start, v_esc_dest)

def print_time_formatted(seconds):
    print(f"Total time for the trip: {int(seconds)} seconds")
    print(f"Readable format: {int(seconds//3600)//24} days or {int(seconds//3600)} hours, {int((seconds%3600)//60)} minutes, {int(seconds%60)} seconds")

def read_planets_user(system):
    while True:
        starting = input("Enter the name of the starting planet:")
        if starting not in system:
            print("Invalid starting planet name. Please try again.")
            continue
        
        destination = input("Enter the name of the destination planet:")
        if destination not in system:
            print("Invalid destination planet name. Please try again.")        
            continue
        break
    return starting, destination

def journey_parameters(starting, destination, system, planet_data, earth_mass, angle1=0, angle2=0):

    rockets = read_rockets("Rocket_Data.txt")
    engine, acc_per_engine = rocket_datas(rockets)
    acceleration = np.float64(engine) * np.float64(acc_per_engine)

    starting_orbit_radius = calculate_orbit_radius_km(system[starting]['orbit_radius'])
    destination_orbit_radius = calculate_orbit_radius_km(system[destination]['orbit_radius'])
    distance = calculate_two_planet_distance(starting_orbit_radius, destination_orbit_radius, angle1, angle2)

    v_esc_cruise = calculate_escaping_cruise(starting, destination, planet_data, earth_mass)
    
    t = calc_time_to_escape(acceleration, v_esc_cruise)
    d0, d1 = calc_distance( planet_data[starting]['diameter'],acceleration, t)
    starting_radius = planet_data[starting]['diameter']/2
    destination_radius = planet_data[destination]['diameter']/2
    d = calculate_d(distance, d0/1000, starting_radius/1000, destination_radius/1000)

    return t, d0, calculate_cruise_time(d, v_esc_cruise), d1, v_esc_cruise

def print_journey_parameters(t, d0, cruise_time, d1, v_esc_cruise):
    print(f"Time to reach cruising velocity: {round(t,2)} seconds")
    print(f"Distance from the starting planet's surface to the point where the ship reaches cruising velocity: {round(d0/1000,2)} km")
    print(f"Time cruising at the nominal velocity: {round(cruise_time,2)} seconds")
    print(f"Distance from the destination planet's surface when the deceleration starts: {round(d0/1000,2)} km")
    print(f"Time for the rocket to decelerate to zero when it reaches the destination planet surface: {round(t,2)} seconds")

    print_time_formatted(calculate_travel_time(t, cruise_time))


if __name__ == "__main__":

    planets = read_planets("Planetary_Data.txt")
    planet_data, earth_mass = planet_datas(planets)

    

    solar_system = read_solar("Solar_System_Data.txt")
    system = solar_datas(solar_system)
    
    starting, destination = read_planets_user(system)

    t, d0, cruise_time, d1, v_esc_cruise = journey_parameters(starting, destination, system, planet_data,earth_mass)

    
    print_journey_parameters(t, d0, cruise_time, d1, v_esc_cruise)
    
    
    #print(f"Distance between {starting} and {destination} is {distance} km")

    #for planet,data in system.items():
    #    print(f"{planet}: {data['period']}, {data['radius']} AU or {calculate_radius_km(data['radius'])}km")
    #    print(" ")

    #print(planet_data['Earth']['diameter'])
    #print(planet_data['Earth']['mass'])