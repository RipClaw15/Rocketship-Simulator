from read_data import read_solar, solar_datas



def calculate_angular_position(period, days):
    return round((((360/period) * days) % 360),2)



if __name__ == "__main__":
    solar_system = read_solar("Solar_System_Data.txt")
    system = solar_datas(solar_system)

    day_input = int(input("Enter the number of days to calculate the planets postinions:"))


    for planet, data in system.items():
        print(f"{planet}: has a {int(data['period'])} day period")
        angular_position = calculate_angular_position(data['period'], day_input)
        print(f"After {day_input} days, the angular position of the planet is {angular_position} degrees")