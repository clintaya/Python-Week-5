# Base Class: Device
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def power_on(self):
        print(f"{self.brand} {self.model} is powering on...")

    def power_off(self):
        print(f"{self.brand} {self.model} is shutting down...")


# Subclass: Smartphone (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        # Call parent constructor
        super().__init__(brand, model)
        self.os = os
        self.storage = storage
        self.__battery = 100   # private attribute (encapsulation)

    def install_app(self, app_name):
        print(f"Installing {app_name} on {self.brand} {self.model}...")

    def check_battery(self):
        print(f"Battery level: {self.__battery}%")

    def use_phone(self, hours):
        self.__battery -= hours * 5
        if self.__battery < 0:
            self.__battery = 0
        print(f"Used phone for {hours} hours. Battery now at {self.__battery}%.")


# Create objects
phone1 = Smartphone("Apple", "iPhone 15", "iOS", "256GB")
phone2 = Smartphone("Samsung", "Galaxy S23", "Android", "512GB")

# Test methods
phone1.power_on()
phone1.install_app("WhatsApp")
phone1.use_phone(3)
phone1.check_battery()
phone1.power_off()

print("")

phone2.power_on()
phone2.install_app("Spotify")
phone2.use_phone(5)
phone2.check_battery()
phone2.power_off()
