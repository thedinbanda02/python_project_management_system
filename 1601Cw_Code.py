import csv
import random


def rff_records():
    global file
    global reader
    file = open("driverdetails.csv", "r")
    reader = csv.reader(file)


def stf_records():
    global file
    global writer
    file = open("driverdetails.csv", "a", newline='')
    writer = csv.writer(file)


def name_validator():
    global d_name
    while True:
        try:
            d_name = str(input("Enter the driver's name: "))
            d_name = d_name.upper()
            break
        except():
            print("Wrong input try again")


def age_validator():
    global d_age
    while True:
        try:
            d_age = int(input("Enter the driver's age: "))
            break
        except():
            print("Wrong input try again")


def team_validator():
    global d_team
    while True:
        try:
            d_team = str(input("Enter the driver's team: "))
            d_team = d_team.upper()
            break
        except():
            print("Wrong input try again")


def car_validator():
    global d_car
    while True:
        try:
            d_car = str(input("Enter the driver's car: "))
            d_car = d_car.upper()
            break
        except():
            print("Wrong input try again")


def c_points_validator():
    global c_points
    while True:
        try:
            c_points = int(input("Enter the driver's current points: "))
            break
        except():
            print("Wrong input try again")


def add_record():
    global d_list
    name_validator()
    age_validator()
    team_validator()
    car_validator()
    c_points_validator()
    d_list = [d_name, d_age, d_team, d_car, c_points]
    stf_records()
    writer.writerow(d_list)
    file.close()


def ddd_record():
    duplicate_list = []
    print("Inorder to delete the record enter the name of the driver")
    name_validator()
    rff_records()
    for row in reader:
        if row[0] == d_name:
            print(row)
            print("This row will be deleted")
            pass
        else:
            duplicate_list.append(row)
    file = open("driverdetails.csv", "w", newline="")
    writer = csv.writer(file)
    writer.writerows(duplicate_list)
    file.close()


def udd_record():
    global d_name
    updated_list = []
    print("Inorder to update the record enter the name of the driver")
    name_validator()
    rff_records()
    for row in reader:
        if row[0] == d_name:
            print(row)
            print("This row is ready to be updated \n"
                  "enter the relevant number \n"
                  " 1- driver name \n"
                  " 2- driver age \n"
                  " 3- driver team \n"
                  " 4- driver car \n"
                  " 5- driver points \n")
            up_column = int(input("Enter the relevant number: "))
            if up_column == 1:
                d_name = str(input("Please enter the new drivers name: "))
                d_name = d_name.upper()
                row[0] = d_name
                updated_list.append(row)
            if up_column == 2:
                up_age = str(input("Please enter the new drivers age: "))
                row[1] = up_age
                updated_list.append(row)
            if up_column == 3:
                up_team = str(input("Please enter the new drivers team: "))
                up_team = up_team.upper()
                row[2] = up_team
                updated_list.append(row)
            if up_column == 4:
                up_car = str(input("Please enter the new drivers car: "))
                up_car = up_car.upper()
                row[3] = up_car
                updated_list.append(row)
            if up_column == 5:
                up_points = str(input("Please enter the new drivers current points: "))
                row[4] = up_points
                updated_list.append(row)

            pass
        else:
            updated_list.append(row)
    file = open("driverdetails.csv", "w", newline="")
    writer = csv.writer(file)
    writer.writerows(updated_list)
    file.close()


def vct_records():
    points = []
    name = []
    team = []
    car = []
    new_points = []
    new_name = []
    new_team = []
    new_car = []
    rff_records()
    for row in reader:
        points.append(row[4])
        name.append(row[0])
        team.append(row[2])
        car.append(row[3])
    file.close()
    while len(points) != 0:
        for letter in points:
            if letter == max(points):
                new_points.append(letter)
                i = points.index(letter)
                new_name.append(name[i])
                new_team.append(team[i])
                new_car.append(car[i])
                del points[i]
                del name[i]
                del team[i]
                del car[i]
    print(".....................................................")
    print("points  . driver's name             . team      . car")
    print(".....................................................")
    for i in range(0, len(new_name)):
        l_p = 8 - len(str(new_points[i]))
        l_n = 25 - len(new_name[i])
        l_t = 10 - len(new_team[i])
        print(str(new_points[i]) + " " * l_p + "| " + new_name[i] + " " * l_n + " | " + new_team[i] + " " * l_t + "| " +
              new_car[i])
        print(".....................................................")


def srr_record():
    srr_list = []
    driver_name = []
    rff_records()
    for row in reader:
        driver_name.append(row[0])
    first = random.choice(driver_name)
    driver_name.remove(first)
    second = random.choice(driver_name)
    driver_name.remove(second)
    third = random.choice(driver_name)
    print("First place: ", first)
    print("Second place: ", second)
    print("Third place: ", third)
    rff_records()
    for row in reader:
        if row[0] == first:
            points = int(row[4])
            n_points = str(points + 10)
            row[4] = n_points
            srr_list.append(row)
        elif row[0] == second:
            points = int(row[4])
            n_points = str(points + 7)
            row[4] = n_points
            srr_list.append(row)

        elif row[0] == third:
            points = int(row[4])
            n_points = str(points + 5)
            row[4] = n_points
            srr_list.append(row)

        else:
            srr_list.append(row)

    file = open("driverdetails.csv", "w", newline="")
    writer = csv.writer(file)
    writer.writerows(srr_list)
    file.close()

    date = []
    file1 = open("date_loca.csv", "r")
    reader1 = csv.reader(file1)
    for row in reader1:
        date.append(row[0])
    race_date = random.choice(date)
    print("**** NEW POINTS OF DRIVERS AT THE RACE HELD ON", race_date, end="  ")
    file1 = open("date_loca.csv", "r")
    reader1 = csv.reader(file1)
    for row in reader1:
        if race_date == row[0]:
            race_location = row[1]
            break
    print("AT", race_location, "****")

    def fixed_length(text, length):
        if len(text) > length:
            text = text[:length]
        elif len(text) < length:
            text = (text + " " * length)[:length]
        return text

    print("." * 120)
    print(".NAME                     ", ".AGE                        ", ".TEAM                      ",
          ".CAR                      ", ".CURRENT POINTS")
    print("." * 120)
    for row in srr_list:
        print(".", end="")
        for column in row:
            print(fixed_length(column, 25), end=" . ")
        print()
        print("." * 120)


print("WELCOME TO THE RALLYCROSS CHAMPIONSHIP MANAGEMENT INTERFACE ")


def function():
    print(" \n"
          "Type ADD for adding driver details\n"
          "Type DDD for deleting\n"
          "Type UDD for updating driver details\n"
          "Type VCT for viewing the rally cross standings table\n"
          "Type SRR for simulating a random race\n"
          "Type VRL for viewing race table sorted according to the date\n"
          "Type STF to save the current data to a text file\n"
          "Type RFF to load data from the saved text file\n"
          "Type ESC to exit the program"
          " \n")
    global command
    while True:
        try:
            command = str(input("Please enter the function that you want to execute: "))
            command = command.lower()
            if len(command) == 3:
                break
            else:
                print("Input is too large")
            pass
        except:
            print("Wrong input try again")


"""------------------------------------------------------------------------------------------------------------------"""

function()

while command != "esc":
    if command == "add":
        while True:
            add_record()
            while True:
                try:
                    op = input("Do you want to add another record, if yes press 'y' else press 'n' to continue: ")
                    op = op.lower()
                    if op == "y" or op == "n":
                        break
                    else:
                        print("Invalid input")
                finally:
                    break
            if op != "y":
                break
    elif command == "ddd":
        while True:
            ddd_record()
            while True:
                try:
                    op = input("Do you want to add another record, if yes press 'y' else press 'n' to continue: ")
                    op = op.lower()
                    if op == "y" or op == "n":
                        break
                    else:
                        print("Invalid input")
                except:
                    print("Invalid input")
            if op != "y":
                break

    elif command == "udd":
        while True:
            udd_record()
            while True:
                try:
                    op = input("Do you want to add another record, if yes press 'y' else press 'n' to continue: ")
                    op = op.lower()
                    if op == "y" or op == "n":
                        break
                    else:
                        print("Invalid input")
                except:
                    print("Invalid input")
            if op != "y":
                break

    elif command == "vct":
        vct_records()

    elif command == "srr":
        srr_record()


    elif command == "rff":
        print("THIS IS YOUR SAVED FILE!")
        rff_records()
        rff_list = []
        for row in reader:
            rff_list.append(row)


        def fixed_length(text, length):
            if len(text) > length:
                text = text[:length]
            elif len(text) < length:
                text = (text + " " * length)[:length]
            return text


        print("." * 120)
        print(".NAME                     ", ".AGE                        ", ".TEAM                      ",
              ".CAR                      ", ".CURRENT POINTS")
        print("." * 120)
        for row in rff_list:
            print(".", end="")
            for column in row:
                print(fixed_length(column, 25), end=" . ")
            print()
            print("." * 120)

    elif command == "stf":
        print("THE DATA YOU ENTERED ARE SAVED!")

    function()
    continue
