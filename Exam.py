# Custom Exception
class SalaryTooLowException(Exception):
    def __init__(self, message="Salary is too low to view car details."):
        self.message = message
        super().__init__(self.message)


# Base Car Class
class Car:
    def __init__(self, brand, model, price, fuel_type, transmission, color):
        self.__brand = brand
        self.__model = model
        self.__price = price
        self.__fuel_type = fuel_type
        self.__transmission = transmission
        self.__color = color

    # Encapsulation (getters)
    def get_brand(self):
        return self.__brand

    def get_model(self):
        return self.__model

    def get_price(self):
        return self.__price

    def get_fuel_type(self):
        return self.__fuel_type

    def get_transmission(self):
        return self.__transmission

    def get_color(self):
        return self.__color

    def get_details(self):
        return {
            "Brand": self.__brand,
            "Model": self.__model,
            "Price": self.__price,
            "Fuel Type": self.__fuel_type,
            "Transmission": self.__transmission,
            "Color": self.__color,
        }


# Showroom Class
class Showroom:
    def __init__(self):
        self.inventory = []

    def view_available_cars(self):
        if not self.inventory:
            print("\nNo cars available in showroom.")
        else:
            print("\nAvailable Cars:")
            for car in self.inventory:
                print(f"- {car.get_model()} ({car.get_brand()})")

    def display_car_details(self, model, salary):
        try:
            if salary < 100000:
                raise SalaryTooLowException()
            for car in self.inventory:
                if car.get_model().lower() == model.lower():
                    print("\nCar Details:")
                    for key, value in car.get_details().items():
                        print(f"{key}: {value}")
                    return
            print("Car not found in inventory.")
        except SalaryTooLowException as e:
            print(f"Access Denied: {e}")

    def sell_car(self, model):
        for car in self.inventory:
            if car.get_model().lower() == model.lower():
                self.inventory.remove(car)
                print(f"\nCar {model} has been sold (removed from inventory).")
                return
        print("Car not found in inventory.")

    def buy_car(self, car):
        self.inventory.append(car)
        print(f"\nCar {car.get_model()} has been added to the showroom.")


# Menu-driven system
def main():
    showroom = Showroom()

    # Pre-added cars
    showroom.buy_car(Car("Toyota", "Corolla", 1500000, "Petrol", "Automatic", "White"))
    showroom.buy_car(Car("Honda", "Civic", 1800000, "Diesel", "Manual", "Black"))
    showroom.buy_car(Car("Tesla", "Model 3", 3500000, "Electric", "Automatic", "Red"))

    while True:
        print("\n===== Car Showroom Management System =====")
        print("1. View Available Cars")
        print("2. Display Car Details")
        print("3. Sell a Car")
        print("4. Buy a Car")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            showroom.view_available_cars()

        elif choice == "2":
            model = input("Enter the model name: ")
            salary = int(input("Enter your salary: "))
            showroom.display_car_details(model, salary)

        elif choice == "3":
            model = input("Enter the model name to sell: ")
            showroom.sell_car(model)

        elif choice == "4":
            brand = input("Enter brand: ")
            model = input("Enter model: ")
            price = int(input("Enter price: "))
            fuel_type = input("Enter fuel type: ")
            transmission = input("Enter transmission: ")
            color = input("Enter color: ")

            new_car = Car(brand, model, price, fuel_type, transmission, color)
            showroom.buy_car(new_car)

        elif choice == "5":
            print("Exiting system. Thank you!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
