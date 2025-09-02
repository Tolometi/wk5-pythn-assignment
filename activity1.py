# Parent class: The general blueprint for a Smartphone
class Smartphone:
    def __init__(self, brand, model, storage_gb):
        """Constructor to initialize the smartphone's attributes."""
        self.brand = brand
        self.model = model
        # Encapsulation: using a "private" attribute with a double underscore
        self.__storage_gb = storage_gb
        self.__is_on = False

    def display_details(self):
        """Method to display the phone's details."""
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.__storage_gb}GB")

    def power_on(self):
        """Method to turn the phone on."""
        self.__is_on = True
        print(f"The {self.model} is now powered on.")

    def power_off(self):
        """Method to turn the phone off."""
        self.__is_on = False
        print(f"The {self.model} is now powered off.")

    def get_storage(self):
        """Encapsulation: a method to safely access the private attribute."""
        return self.__storage_gb

# Child class: A specific type of smartphone that inherits from Smartphone
class ProSmartphone(Smartphone):
    def __init__(self, brand, model, storage_gb, camera_mp):
        """Constructor for ProSmartphone, calling the parent's constructor."""
        # Use super() to initialize attributes from the parent class
        super().__init__(brand, model, storage_gb)
        self.camera_mp = camera_mp
    def take_photo(self):
        """Specialized method for the pro version."""
        if self._Smartphone__is_on:  # Accessing the "private" attribute for demonstration
            print(f"📸 Taking a high-resolution photo with the {self.camera_mp}MP camera.")
        else:
            print("The phone must be on to take a photo.")

    # Polymorphism: Override the parent's method
    def display_details(self):
        """Override the display_details method for the Pro model."""
        super().display_details()
        print(f"Camera: {self.camera_mp} megapixels.")

# Create objects and use the methods
print("--- Standard Smartphone Object ---")
my_phone = Smartphone("Samsung", "Galaxy S23", 256)
my_phone.display_details()
my_phone.power_on()

print("\n--- Pro Smartphone Object ---")
my_pro_phone = ProSmartphone("Apple", "iPhone 15 Pro", 512, 48)
my_pro_phone.display_details()
my_pro_phone.power_on()
my_pro_phone.take_photo(