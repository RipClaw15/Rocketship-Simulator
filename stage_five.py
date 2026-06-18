from read_data import planet_datas, read_planets, read_rockets, read_solar, rocket_datas, solar_datas
from stage_four import calculate_angular_position
from stage_three import calculate_orbit_radius_km, calculate_two_planet_distance, calculate_d, calculate_cruise_time, calculate_travel_time, print_time_formatted, read_planets_user, journey_parameters, print_journey_parameters
import numpy as np

def polar_to_cartesian(radius, angle):
    x = radius * np.cos(np.radians(angle))
    y = radius * np.sin(np.radians(angle))
    return x, y

def start_to_obstacle(A,B, obstacle):

    A_B = B - A
    A_O = obstacle - A
    
    cross = A_B[0] * A_O[1] - A_B[1] * A_O[0]
    # distanta perpendiculara 
    return abs(cross) / np.linalg.norm(A_B)

def is_obstacle_between(A,B, obstacle):
    A_B = B - A
    A_O = obstacle - A
    t = np.dot(A_O, A_B) / np.dot(A_B, A_B)
    return 0 <= t <= 1

def has_obstacle_between(starting, destination, system, planet_data, time):
    starting_orbit_radius = calculate_orbit_radius_km(system[starting]['orbit_radius'])
    destination_orbit_radius = calculate_orbit_radius_km(system[destination]['orbit_radius'])
    angular_position1 = calculate_angular_position(system[starting]['period'], time)
    angular_position2 = calculate_angular_position(system[destination]['period'], time)

    planet1_x, planet1_y = polar_to_cartesian(starting_orbit_radius, angular_position1)
    planet2_x, planet2_y = polar_to_cartesian(destination_orbit_radius, angular_position2)

    for planet, data in system.items():
        if planet != starting and planet != destination:
            planet_orbit_radius = calculate_orbit_radius_km(data['orbit_radius'])
            planet_angular_position = calculate_angular_position(data['period'], time)
            planet_x, planet_y = polar_to_cartesian(planet_orbit_radius, planet_angular_position)

            distance_to_path = start_to_obstacle(np.array([planet1_x, planet1_y]), np.array([planet2_x, planet2_y]), np.array([planet_x, planet_y]))
            between = is_obstacle_between(np.array([planet1_x, planet1_y]), np.array([planet2_x, planet2_y]), np.array([planet_x, planet_y]))

            planet_radius_km = np.float64(planet_data[planet]['diameter']) / 2

            if between and distance_to_path <= planet_radius_km:
                return True, planet
    return False, None

def best_day_launch(starting, destination, system, planet_data, earth_mass,  max_days= 3650, time = 36500):
    best_day = None
    
    min_distance = float('inf')
    # Putem optimiza cautarea
    for day in range(time, time + max_days):
        # Trebuie sa convertim din coordonate polare in coordonate carteziene
        angular_position1 = calculate_angular_position(system[starting]['period'], day)
        angular_position2 = calculate_angular_position(system[destination]['period'], day)

        starting_orbit_radius = calculate_orbit_radius_km(system[starting]['orbit_radius'])
        destination_orbit_radius = calculate_orbit_radius_km(system[destination]['orbit_radius'])
        distance = calculate_two_planet_distance(starting_orbit_radius, destination_orbit_radius, angular_position1, angular_position2)

        
        has_obstacle, obstacle_planet = has_obstacle_between(starting, destination, system, planet_data, day)
        
            
        if not has_obstacle and distance < min_distance:
            min_distance = distance
            best_day = day

    return best_day, min_distance


if __name__ == "__main__":

    time = 36500 # 100 ani egal cu 365 * 100  

    planets = read_planets("Planetary_Data.txt")
    planet_data, earth_mass = planet_datas(planets)

    rockets = read_rockets("Rocket_Data.txt")
    engine, acc_per_engine = rocket_datas(rockets)
    acceleration = np.float64(engine) * np.float64(acc_per_engine)

    solar_system = read_solar("Solar_System_Data.txt")
    system = solar_datas(solar_system)

    starting, destination = read_planets_user(system)
    angular_position1 = calculate_angular_position(system[starting]['period'], time)
    angular_position2 = calculate_angular_position(system[destination]['period'], time)

    print(f"After {time} days, the angular position of {starting} is {angular_position1} degrees")
    print(f"After {time} days, the angular position of {destination} is {angular_position2} degrees")
    starting_orbit_radius = calculate_orbit_radius_km(system[starting]['orbit_radius'])
    destination_orbit_radius = calculate_orbit_radius_km(system[destination]['orbit_radius'])
    distance = calculate_two_planet_distance(starting_orbit_radius, destination_orbit_radius, angular_position1, angular_position2)
    print(f"Distance between {starting} and {destination} is {round(distance/1000,2)} million km")

    # Trebuie sa convertim din coordonate polare in coordonate carteziene
    planet1_x, planet1_y = polar_to_cartesian(starting_orbit_radius, angular_position1)
    planet2_x, planet2_y = polar_to_cartesian(destination_orbit_radius, angular_position2)
    print(f"Cartesian coordinates of {starting}: ({round(planet1_x/1000,2)} million km, {round(planet1_y/1000,2)} million km)")
    print(f"Cartesian coordinates of {destination}: ({round(planet2_x/1000,2)} million km, {round(planet2_y/1000,2)} million km)")

    # Verificam daca sunt planete intre starting si destination

    has_obstacle, obstacle_planet = has_obstacle_between(starting, destination, system, planet_data, time)
    if has_obstacle:
        print(f"There is an obstacle planet between {starting} and {destination}: {obstacle_planet}")
    else:
        print(f"There are no obstacle planets between {starting} and {destination}")

    # Cautam cea mai buna zi de lansare in urmatorii 10 ani
    best_day, min_distance = best_day_launch(starting, destination, system, planet_data, earth_mass, max_days=3650, time = time)
    
    if best_day is None:
        print(f"There is no good day to launch in the next 10 years")
    
    else:
        wait_days = best_day - time
        print(f"The best day to launch is in {wait_days} days or after {best_day} days with a distance of {round(min_distance/1000,2)} million km")

        print(f"Planet positions at transfer window: {best_day} days")
        for planet in system:
            angular_position = calculate_angular_position(system[planet]['period'], best_day)
            print(f"{planet}: {angular_position} degrees")
        

        print(" Journey parameters at transfer window: ")
        angle1_best = calculate_angular_position(system[starting]['period'], best_day)
        angle2_best = calculate_angular_position(system[destination]['period'], best_day)
        t, d0, cruise_time, d1, v_esc_cruise = journey_parameters(starting, destination, system, planet_data, earth_mass, angle1_best, angle2_best)
        print_journey_parameters(t, d0, cruise_time, d1, v_esc_cruise)
        
    

    """ for planet, data in system.items():
        if planet != starting and planet != destination:
            planet_orbit_radius = calculate_orbit_radius_km(data['orbit_radius'])
            planet_angular_position = calculate_angular_position(data['period'], time)
            planet_x, planet_y = polar_to_cartesian(planet_orbit_radius, planet_angular_position)

            # Verificam daca planeta se afla pe segmentul dintre cele doua planete

            distance_to_path = start_to_obstacle(np.array([planet1_x, planet1_y]), np.array([planet2_x, planet2_y]), np.array([planet_x, planet_y]))
            between = is_obstacle_between(np.array([planet1_x, planet1_y]), np.array([planet2_x, planet2_y]), np.array([planet_x, planet_y]))

            planet_radius_km = np.float64(planet_data[planet]['diameter']) / 2

            if between and distance_to_path <= planet_radius_km:
                print(f"Planet {planet} is between {starting} and {destination} and is an obstacle with a distance of {round(distance_to_path,2)} km to the path")
             """