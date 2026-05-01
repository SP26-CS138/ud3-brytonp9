'''
DEVELOPER(S): Bryton Perguson
COLLABORATORS: None
DATE: 4/30/2026
'''

"""
This is an improved version of my UD2 car maintenance tracker.
Instead of only checking cars one time, this version works like a small garage app.
The user can add cars, view saved cars, check maintenance, and save data to a file.

This version uses:
- file input
- file output
- a list
- dictionaries
- functions
"""

##########################################
# IMPORTS:
# No imports needed for this program
##########################################



##########################################
# FUNCTIONS:
##########################################

FILE_NAME = "garage.txt"


## FROM UD2
def get_int(prompt):
    text = input(prompt)
    return int(text)


## FROM UD2
def calc_miles_since(current_miles, last_service_miles):
    return current_miles - last_service_miles


## FROM UD2
def calc_miles_left(miles_since, interval_miles):
    return interval_miles - miles_since


## FROM UD2 determines if service is due now, within the year, or later
def get_status(miles_left, yearly_miles):
    if miles_left <= 0:
        return "DUE NOW"
    elif miles_left <= yearly_miles:
        return "DUE WITHIN THE YEAR"
    else:
        return "NOT DUE ANYTIME SOON"


#reads the saved car data from the file and loads it into a list of dictionaries
def load_garage():
    garage = []

    try:
        file = open(FILE_NAME, "r")

        for line in file:
            parts = line.strip().split(",")

            if len(parts) == 8:
                car = {
                    "owner": parts[0],
                    "car": parts[1],
                    "mileage": int(parts[2]),
                    "yearly_miles": int(parts[3]),
                    "oil": int(parts[4]),
                    "tires": int(parts[5]),
                    "air_filter": int(parts[6]),
                    "coolant": int(parts[7])
                }

                garage.append(car)

        file.close()

    except FileNotFoundError:
        garage = []

    return garage


#writes car data from the list into the file so it can be saved 
def save_garage(garage):
    file = open(FILE_NAME, "w")

    for car in garage:
        line = (
            car["owner"] + "," +
            car["car"] + "," +
            str(car["mileage"]) + "," +
            str(car["yearly_miles"]) + "," +
            str(car["oil"]) + "," +
            str(car["tires"]) + "," +
            str(car["air_filter"]) + "," +
            str(car["coolant"]) + "\n"
        )

        file.write(line)

    file.close()


#adds a car from user input, creates a dictionary for one car, adds the car to a list
def add_car(garage):
    print()
    print("Add a Car to the Garage")
    print("-----------------------")

    owner = input("Owner name: ")
    owner = owner.title()

    car_name = input("Car name: ")
    car_name = car_name.title()

    mileage = get_int("Current mileage: ")
    one_way_commute = get_int("One-way commute miles: ")
    days_per_week = get_int("Commute days per week: ")

    yearly_miles = one_way_commute * 2 * days_per_week * 52

    print()
    print("Enter the mileage when each service was last done.")

    oil = get_int("Last oil change mileage: ")
    tires = get_int("Last tire replacement mileage: ")
    air_filter = get_int("Last air filter mileage: ")
    coolant = get_int("Last coolant change mileage: ")

    car = {
        "owner": owner,
        "car": car_name,
        "mileage": mileage,
        "yearly_miles": yearly_miles,
        "oil": oil,
        "tires": tires,
        "air_filter": air_filter,
        "coolant": coolant
    }

    garage.append(car)
    save_garage(garage)

    print()
    print(car_name + " was added to the garage and saved.")


#displays all saved cars in list format
def view_garage(garage):
    print()
    print("Saved Garage")
    print("------------")

    if len(garage) == 0:
        print("No cars saved yet.")
    else:
        number = 1

        for car in garage:
            print(str(number) + ". " + car["owner"] + " - " + car["car"])
            print("   Mileage: " + str(car["mileage"]))
            print("   Estimated yearly miles: " + str(car["yearly_miles"]))
            number = number + 1


## UD 2, prints the main details for a service
def service_line(service_name, current_miles, last_service_miles, interval_miles, yearly_miles):
    miles_since = calc_miles_since(current_miles, last_service_miles)
    miles_left = calc_miles_left(miles_since, interval_miles)
    status = get_status(miles_left, yearly_miles)

    print(service_name)
    print("Miles since last service: " + str(miles_since))
    print("Miles left: " + str(miles_left))
    print("Status: " + status)
    print()

#lets user select a car to view its maint status
def check_car(garage):
    if len(garage) == 0:
        print()
        print("No cars are saved yet.")
        return

    view_garage(garage)

    print()
    choice = get_int("Which car number do you want to check? ")

    if choice < 1 or choice > len(garage):
        print("That car number does not exist.")
    else:
        car = garage[choice - 1]

        print()
        print("Maintenance Check")
        print("-----------------")
        print("Owner: " + car["owner"])
        print("Car: " + car["car"])
        print("Current mileage: " + str(car["mileage"]))
        print()

        service_line("Oil Change", car["mileage"], car["oil"], 5000, car["yearly_miles"])
        service_line("Tire Replacement", car["mileage"], car["tires"], 30000, car["yearly_miles"])
        service_line("Air Filter", car["mileage"], car["air_filter"], 12000, car["yearly_miles"])
        service_line("Coolant", car["mileage"], car["coolant"], 60000, car["yearly_miles"])


#allows user to be able to change the car's mileage to continually use this "app" for a long time
def update_mileage(garage):
    if len(garage) == 0:
        print()
        print("No cars are saved yet.")
        return

    view_garage(garage)

    print()
    choice = get_int("Which car number needs a mileage update? ")

    if choice < 1 or choice > len(garage):
        print("That car number does not exist.")
    else:
        new_mileage = get_int("Enter the new current mileage: ")
        garage[choice - 1]["mileage"] = new_mileage
        save_garage(garage)

        print()
        print("Mileage updated and saved.")


##########################################
# MAIN PROGRAM:
##########################################

def main():
    garage = load_garage()

    print("Welcome to the UD3 Car Maintenance Garage")

    choice = ""

    while choice != "5":
        print()
        print("Main Menu")
        print("---------")
        print("1. Add a car")
        print("2. View saved cars")
        print("3. Check maintenance for a car")
        print("4. Update car mileage")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_car(garage)

        elif choice == "2":
            view_garage(garage)

        elif choice == "3":
            check_car(garage)

        elif choice == "4":
            update_mileage(garage)

        elif choice == "5":
            print()
            print("Garage saved.")

        else:
            print()
            print("Please choose a number from 1 to 5.")


if __name__ == "__main__":
    main()