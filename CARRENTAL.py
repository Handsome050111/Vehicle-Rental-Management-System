class Vehicle:
    def __init__(self, name, rent):
        self.name = name
        self.rent = rent
        self.available = True


class RentalSystem:
    def __init__(self):
        self.brands = {
            "Toyota": [
                Vehicle("Corolla", 5000),
                Vehicle("Yaris", 4500),
                Vehicle("Camry", 8000),
                Vehicle("Fortuner", 12000)
            ],
            "Honda": [
                Vehicle("Civic", 6000),
                Vehicle("City", 4800),
                Vehicle("BR-V", 7000)
            ],
            "Suzuki": [
                Vehicle("Mehran", 2500),
                Vehicle("Alto", 3000),
                Vehicle("Cultus", 3500)
            ]
        }

    # ---------------- ADMIN FUNCTIONS ----------------
    def add_vehicle(self):
        print("\nAvailable Brands:")
        for brand in self.brands:
            print("-", brand)

        brand = input("Enter Brand Name: ")

        if brand not in self.brands:
            print("❌ Brand does not exist.")
            return

        name = input("Enter Vehicle Name: ")
        rent = float(input("Enter Rent per Day: "))

        self.brands[brand].append(Vehicle(name, rent))
        print("✅ Vehicle added successfully.")

    def view_vehicles(self):
        print("\n----- All Vehicles -----")
        for brand, cars in self.brands.items():
            print(f"\nBrand: {brand}")
            for car in cars:
                status = "Available" if car.available else "Rented"
                print(f"{car.name} | Rs.{car.rent} | {status}")

    # ---------------- USER FUNCTIONS ----------------
    def view_available_vehicles(self):
        print("\nAvailable Brands:")
        for brand in self.brands:
            print("-", brand)

        brand_choice = input("\nSelect Brand: ")

        if brand_choice in self.brands:
            print(f"\nAvailable {brand_choice} Cars:")
            for car in self.brands[brand_choice]:
                if car.available:
                    print(f"{car.name} | Rs.{car.rent}")
        else:
            print("❌ Invalid brand selected.")

    def rent_vehicle(self):
        print("\nAvailable Brands:")
        for brand in self.brands:
            print("-", brand)

        brand_choice = input("\nSelect Brand: ")

        if brand_choice not in self.brands:
            print("❌ Invalid brand.")
            return

        print(f"\nAvailable {brand_choice} Cars:")
        for car in self.brands[brand_choice]:
            if car.available:
                print(f"{car.name} | Rs.{car.rent}")

        car_name = input("\nEnter Car Name to Rent: ")

        for car in self.brands[brand_choice]:
            if car.name.lower() == car_name.lower() and car.available:
                days = int(input("Enter rental days: "))
                total = days * car.rent

                print("\n----- Rental Confirmation -----")
                print(f"Brand        : {brand_choice}")
                print(f"Car          : {car.name}")
                print(f"Rent / Day   : Rs.{car.rent}")
                print(f"Days         : {days}")
                print(f"Total Price : Rs.{total}")

                confirm = input("Confirm rental? (yes/no): ")

                if confirm.lower() == "yes":
                    car.available = False

                    print("\n✅ RENTAL SUCCESSFUL")
                    print("Thank you for using Vehicle Rental Management System.")
                    print("Have a safe journey 🚗")

                    exit()  # 🔴 PROGRAM TERMINATES HERE

                else:
                    print("\n❌ Rental cancelled.")
                    return

        print("❌ Car not available.")

    def return_vehicle(self):
        name = input("Enter Vehicle Name to Return: ")

        for cars in self.brands.values():
            for car in cars:
                if car.name.lower() == name.lower() and not car.available:
                    car.available = True
                    print("✅ Vehicle returned successfully.")
                    return

        print("❌ Invalid Vehicle Name or vehicle already available.")


# ---------------- MAIN PROGRAM ----------------
system = RentalSystem()

while True:
    print("\n====== Vehicle Rental Management System ======")
    print("1. Admin")
    print("2. User")
    print("3. Exit")

    main_choice = input("Select your role: ")

    # ---------------- ADMIN MENU ----------------
    if main_choice == "1":
        while True:
            print("\n--- Admin Menu ---")
            print("1. Add Vehicle")
            print("2. View All Vehicles")
            print("3. Back")

            admin_choice = input("Enter choice: ")

            if admin_choice == "1":
                system.add_vehicle()
            elif admin_choice == "2":
                system.view_vehicles()
            elif admin_choice == "3":
                break
            else:
                print("❌ Invalid choice.")

    # ---------------- USER MENU ----------------
    elif main_choice == "2":
        while True:
            print("\n--- User Menu ---")
            print("1. View Available Vehicles")
            print("2. Rent Vehicle")
            print("3. Return Vehicle")
            print("4. Back")

            user_choice = input("Enter choice: ")

            if user_choice == "1":
                system.view_available_vehicles()
            elif user_choice == "2":
                system.rent_vehicle()
            elif user_choice == "3":
                system.return_vehicle()
            elif user_choice == "4":
                break
            else:
                print("❌ Invalid choice.")

    elif main_choice == "3":
        print("Thank you for using our system.")
        break

    else:
        print("❌ Invalid selection.")
