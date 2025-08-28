# Base class
class Device:
    def __init__(self, brand, model):
        self._brand = brand      # protected attribute
        self._model = model

    def device_info(self):
        return f"{self._brand} {self._model}"


# Derived class
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)   # Call parent constructor
        self.__storage = storage         # private attribute (encapsulation)
        self.__battery = battery

    def make_call(self, number):
        print(f"📞 Calling {number} from {self.device_info()}")

    def browse_internet(self):
        print(f"🌍 Browsing the internet on {self.device_info()}")

    # Encapsulation: controlled access
    def get_battery(self):
        return f"🔋 Battery: {self.__battery}%"

    def charge(self):
        self.__battery = 100
        print("⚡ Phone fully charged!")


# Create objects
phone1 = Smartphone("Samsung", "Galaxy S23", "256GB", 85)
phone2 = Smartphone("Apple", "iPhone 14", "128GB", 50)

# Use methods
phone1.make_call("0723456789")
phone2.browse_internet()
print(phone1.get_battery())
phone2.charge()
print(phone2.get_battery())
