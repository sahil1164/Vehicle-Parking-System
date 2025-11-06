import csv

def show_all():
    try:
        f = open('records.csv', 'r')
        cv = csv.reader(f)
        for i in cv:
            print(i)
        f.close()
    except FileNotFoundError:
        print("No records found.")


def modify_entry():
    try:
        f = open('records.csv', 'r')
        f.close()
        with open('records.csv', 'r+') as f:
            X = input("Enter vehicle no. : ")
            X = X.strip()
            X = X.upper()
            cv = csv.reader(f)
            U = 0
            AB = []
            for i in cv:
                if i[0].upper() == X.upper():
                    print(i)
                    Z = input("Is this the entry you want to modify? (Yes or No): ")
                    Z = Z.upper()
                    if Z.strip() == "YES" or Z.strip() == "Y":
                        Y = int(input("Which value do you want to change? (Enter index) : "))
                        while Y > 11:
                            print("Index value cannot exceed 11.")
                            Y = int(input("Which value do you want to change? (Enter index) : "))
                        i[Y] = input("Enter new value : ")
                        i[Y] = i[Y].upper()
                        U = U + 1
                AB.append(i)
            if U == 0:
                print("No more records match this no.")
            else:
                f.truncate(0)
                f.seek(0)
                cwb = csv.writer(f)
                cwb.writerows(AB)
    except FileNotFoundError:
        print("No records found.")


def display_entry():
    try:
        with open('records.csv', 'r') as f:
            X = input("Enter vehicle no. to search : ")
            X = X.strip()
            X = X.upper()
            cfile = csv.reader(f)
            U = 0
            for i in cfile:
                if i[0].upper() == X.upper():
                    print(i)
                    U = U + 1
            if U == 0:
                print("No record matches with this no.")
    except FileNotFoundError:
        print("No records found.")


def intro():
    print("------------------------------------------")
    print("Welcome to vehicle parking !!!")
    print("------------------------------------------")
    print()

def vehicle_entry():
    try:
        f = open('records.csv', 'r')
        f.close()
        with open('records.csv', 'a') as f:
            cv = csv.writer(f, delimiter=',')
            VehicleNo = input("Enter vehicle no : ")
            while len(VehicleNo.strip()) > 12:
                print("Incorrect vehicle no.")
                VehicleNo = input("Enter vehicle no : ")
            VehicleNo = VehicleNo.strip()
            VehicleNo = VehicleNo.upper()
            TokenNo = int(input("Enter. token no. : "))
            Vtype = input("Enter vehicle type (Ex:- Car,Bike) : ")
            Vtype = Vtype.strip()
            Vtype = Vtype.upper()
            Name = input("Enter name : ")
            Name = Name.strip()
            W = True
            while W:
                if Name.isalpha():
                    W = False
                else:
                    print("Incorrect input for name.")
                    Name = input("Enter name : ")
                    Name = Name.strip()
            Name = Name.upper()
            Mobile = int(input("Enter mobile no. : "))
            while len(str(Mobile)) > 14:
                print("Invalid no.")
                Mobile = int(input("Enter mobile no. : "))
            TOEntry = input("Enter time of entry in 24 hour format (Ex:- 0600 , 1600) : ")
            TOEntry = TOEntry.strip()
            while len(TOEntry.strip()) != 4:
                print("Invalid Input")
                TOEntry = input("Enter time of entry in 24 hour format (Ex:- 0600 , 1600) : ")
            W = True
            while W:
                if TOEntry.isdigit():
                    W = False
                else:
                    print("Invalid Input")
                    TOEntry = input("Enter time of entry in 24 hour format (Ex:- 0600 , 1600) : ")
                    TOEntry = TOEntry.strip()
            VIDate = input("Enter date of vehicle entry in DD format (Ex:- 13 , 02) : ")
            while len(VIDate.strip()) != 2 or int(VIDate.strip()) > 31 or int(VIDate.strip()) < 1:
                print("Invalid Input")
                VIDate = input("Enter date of vehicle entry in DD format (Ex:- 13 , 02) : ")
            W = True
            while W:
                if VIDate.isdigit():
                    W = False
                else:
                    print("Invalid Input")
                    VIDate = input("Enter date of vehicle entry in DD format (Ex:- 13 , 02) : ")
            VIDate = VIDate.strip()
            cv.writerow([VehicleNo, TokenNo, Vtype, Name, Mobile, TOEntry, '', VIDate, '', '', ''])
    except FileNotFoundError:
        create()


def vehicle_exit():
    try:
        f = open('records.csv', 'r')
        f.close()
        with open('records.csv', 'r+') as f:
            X = input("Enter Vehicle no. : ")
            X = X.strip().upper()
            cfile = csv.reader(f)
            AB = []
            U = 0
            for i in cfile:
                if i[0].upper() == X and i[6] == '':
                    print(i)
                    S = input("Is this the vehicle that is exiting the parking? (Yes or No) : ")
                    S = S.strip()
                    if S.upper() == "Y" or S.upper() == "YES":
                        TOExit = input("Enter time of exit in 24 hour format (Ex:- 0600 , 1600) : ")
                        while len(TOExit.strip()) != 4:
                            print("Invalid Input")
                            TOExit = input("Enter time of exit in 24 hour format (Ex:- 0600 , 1600) : ")
                        W = True
                        while W:
                            if TOExit.isdigit():
                                W = False
                            else:
                                print("Invalid Input")
                                TOExit = input("Enter time of exit in 24 hour format (Ex:- 0600 , 1600) : ")
                        TOExit = TOExit.strip()
                        VODate = input("Enter date of vehicle exit in DD format (Ex:- 13 , 02) : ")
                        while len(VODate.strip()) != 2 or int(VODate.strip()) > 31 or int(VODate.strip()) < 1:
                            print("Invalid Input")
                            VODate = input("Enter date of vehicle exit in DD format (Ex:- 13 , 02) : ")
                        W = True
                        while W:
                            if VODate.isdigit():
                                W = False
                            else:
                                print("Invalid Input")
                                VODate = input("Enter date of vehicle exit in DD format (Ex:- 13 , 02) : ")
                        VODate = VODate.strip()

                        if i[2].upper() == "CAR":
                            charge = 40
                        elif i[2].upper() == 'BIKE':
                            charge = 30
                        else:
                            charge = 50

                        if i[7] == VODate:
                            hrs = (int(TOExit) - int(i[5])) // 100
                            tariff = hrs * charge
                        else:
                            days = int(VODate) - int(i[7])
                            hrs = ((int(TOExit) - int(i[5])) // 100) + (days * 24)
                            tariff = hrs * charge

                        if tariff < 0:
                            print("Error occurred")
                            print("Please try again with valid inputs.")
                        else:
                            i[9] = tariff
                            print("Tariff : ", tariff)
                            Payment_status = input("Enter payment status (paid or not paid) : ")
                            i[10] = Payment_status
                            i[6] = TOExit
                            i[8] = VODate
                            U = U + 1
                AB.append(i)

            if U == 0:
                print("No other record matches the no.")
            else:
                with open('records.csv', 'w', newline='') as f:
                    cwb = csv.writer(f)
                    cwb.writerows(AB)
    except FileNotFoundError:
        print("No records found.")


def search_entry():
    try:
        with open('records.csv', 'r') as f:
            X = input("Enter vehicle no. to search : ")
            X = X.strip().upper()
            cfile = csv.reader(f)
            U = 0
            for i in cfile:
                if i[0].upper() == X and i[6].strip() == '':
                    print(i)
                    U = U + 1
            if U == 0:
                print("No currently parked vehicle matches this no.")
    except FileNotFoundError:
        print("No records found.")


def create():
    with open('records.csv', 'w') as f:
        cv = csv.writer(f, delimiter=',')
        cv.writerow(['VehicleNo', 'TokenNo', 'VType', 'Name', 'Mobile', 'TOEntry',
                     'TOExit', 'VIDate', 'VODate', 'Tariff', 'Payment status'])
        VehicleNo = input("Enter vehicle no : ")
        while len(VehicleNo.strip()) > 12:
            print("Incorrect vehicle no.")
            VehicleNo = input("Enter vehicle no : ")
        VehicleNo = VehicleNo.strip().upper()
        TokenNo = int(input("Enter token no. : "))
        Vtype = input("Enter vehicle type (Ex:- Car, Bike) : ").strip().upper()
        Name = input("Enter name : ").strip()
        W = True
        while W:
            if Name.isalpha():
                W = False
            else:
                print("Incorrect input for name.")
                Name = input("Enter name : ").strip().upper()
        Mobile = int(input("Enter mobile no. : "))
        while len(str(Mobile)) > 14:
            print("Invalid no.")
            Mobile = int(input("Enter mobile no. : "))
        TOEntry = input("Enter time of entry in 24 hour format (Ex:- 0600 , 1600) : ")
        while len(TOEntry.strip()) != 4:
            print("Invalid Input")
            TOEntry = input("Enter time of entry in 24 hour format (Ex:- 0600 , 1600) : ")
        W = True
        while W:
            if TOEntry.strip().isdigit():
                W = False
            else:
                print("Invalid Input")
                TOEntry = input("Enter time of entry in 24 hour format (Ex:- 0600 , 1600) : ")
        TOEntry = TOEntry.strip()
        VIDate = input("Enter date of vehicle entry in DD format (Ex:- 13 , 02) : ")
        while len(VIDate.strip()) != 2 or int(VIDate.strip()) > 31 or int(VIDate.strip()) < 1:
            print("Invalid Input")
            VIDate = input("Enter date of vehicle entry in DD format (Ex:- 13 , 02) : ")
        W = True
        while W:
            if VIDate.isdigit():
                W = False
            else:
                print("Invalid Input")
                VIDate = input("Enter date of vehicle entry in DD format (Ex:- 13 , 02) : ")
        VIDate = VIDate.strip()
        cv.writerow([VehicleNo, TokenNo, Vtype, Name, Mobile, TOEntry, '', VIDate, '', '', ''])


def showrecords():
    try:
        with open("records.csv", 'r') as f:
            cfile = csv.reader(f)
            for i in cfile:
                print(i)
    except FileNotFoundError:
        print('No records found')


def current_vehicles():
    try:
        with open('records.csv', 'r') as f:
            cfile = csv.reader(f)
            for i in cfile:
                if i[6].strip() == "":
                    print(i)
    except FileNotFoundError:
        print("No records found.")


def occupied_tokens():
    try:
        with open('records.csv', 'r') as f:
            cfile = csv.reader(f)
            U = 0
            print("Current using token no. :-")
            for i in cfile:
                if i[8] == '':
                    print(i[1])
                    U = U + 1
            if U == 0:
                print("No token no. found")
            print()
    except FileNotFoundError:
        print("No records found.")


def showmenu():
    print("1. Admin:- (a) Show all entries (b) Modify Entry (c) Display Entry (d) Exit")
    print("2. Service:- (a) Vehicle Entry (b) Vehicle Exit (c) Search a currently parked Vehicle (d) Exit")
    print("3. Reports:- (a) Currently parked Vehicles (b) Currently using Token No. (c) Exit")
    print()


intro()
showmenu()

while True:
    print()
    opt = input("1: Admin , 2: Service , 3: Reports , 4: Show Menu , 5: Quit . Enter no.: ")

    if opt.strip() == '1':
        opt_ = input("1: Show all entries , 2: Modify Entry , 3: Display Entry , 4: Quit . Enter no.: ")
        if opt_.strip() == "1":
            show_all()
        elif opt_.strip() == '2':
            modify_entry()
        elif opt_.strip() == "3":
            display_entry()
        else:
            break

    elif opt.strip() == '2':
        opt_ = input("1: Vehicle Entry , 2: Vehicle Exit , 3: Search a currently parked vehicle , 4: Quit . Enter no.: ")
        if opt_.strip() == "1":
            vehicle_entry()
            print()
        elif opt_.strip() == '2':
            vehicle_exit()
            print()
        elif opt_.strip() == "3":
            search_entry()
            print()
        else:
            break

    elif opt.strip() == '3':
        opt_ = input("1: Currently parked vehicles , 2: Currently using token no. , 3: Quit . Enter no.: ")
        if opt_.strip() == "1":
            current_vehicles()
            print()
        elif opt_.strip() == '2':
            occupied_tokens()
            print()
        else:
            break

    elif opt.strip() == '4':
        showmenu()
        print()

    else:
        break