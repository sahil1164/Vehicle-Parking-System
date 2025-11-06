# Vehicle Parking Management System
A simple, menu-driven Python application to manage vehicle parking records.
This system records the entry and exit of vehicles, calculates parking tariffs, and stores all information using a CSV file.

---

## ➡️ Objective

The objective of this project is to develop a Vehicle Parking management system that enables the time management ,billing and control of information regarding vehicles using number plate number and other relevant data.

The system will record and display information such as the entry and exit of heavy and
light vehicles and maintain a listing of vehicles using the parking lot along with other useful information such as owner’s name and mobile no. It will determine the cost per vehicle according to their time consumption.


---

## ➡️ Data Design
| **Data Item** | **Data Type** | **Description** |
|----------------|---------------|------------------|
| VehicleNo | String | Vehicle number plate |
| VType | String | Type of Vehicle (Car, Bike, Truck, etc.) |
| TokenNo | Integer | Unique token assigned to each vehicle |
| Tariff | Integer | Calculated parking cost |
| Name | String | Owner’s name |
| Mobile | Integer | Owner’s mobile number |
| TOEntry | String | Time of Entry (24-hour format) |
| TOExit | String | Time of Exit (24-hour format) |
| VIDate | String | Vehicle In Date |
| VODate | String | Vehicle Out Date |

---

### ➡️ Sample Data
| **VehicleNo** | **VType** | **TokenNo** | **Name** | **Mobile** | **TOEntry** | **TOExit** | **Tariff** |
|----------------|------------|--------------|------------|--------------|--------------|--------------|--------------|
| UP18BU9191 | Car | 21 | Aditya | 9821215397 | 0900 | 1300 | 40×4=160 |
| PB65AD2145 | Truck | 34 | Raghav | 9914082299 | 1200 | 1800 | 50×6=300 |
| WB06P2535 | Bike | 42 | Atharva | 9837043838 | 2000 | 2300 | 30×3=90 |

### ➡️ Menu Options

| **Main Menu** | **Sub Menus** |
|----------------|----------------|
| **Admin** | Show all entries, Modify Entry, Display Entry, Exit |
| **Service** | Vehicle Entry, Vehicle Exit, Search a currently parked vehicle, Exit |
| **Reports** | Currently parked Vehicles, Currently using Token No., Exit |


### ➡️ Validations and Add-on Features

- VehicleNo should be of the correct format.
- TOEntry and TOExit should be in 24-hour format.
- Name should not have any digits.
- Mobile number should be of valid length.
- VODate and VIDate should be in the correct date format.
- System calculates tariff automatically based on time spent.
- Displays currently parked vehicles and occupied token numbers.
- Provides Admin, Service, and Reports menu options for easy use.

## Project Structure

```
Vehicle-Parking-System/
│
├── vehicle_parking_system.py   # Main Python program file
├── records.csv                 # CSV file storing vehicle data
└── README.md                   # Project documentation
```

---

## 🛠️ Technologies Used

- **Language:** Python 3  
- **Libraries:** csv (for file handling)  
- **Tools:** VS Code
