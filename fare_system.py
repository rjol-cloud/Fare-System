# CS3 Pair Assessment: Fare System
# Authors: (Lexie Anika H. Husain)
# Section: (9 - Cesium)

from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Abstract base class for every public vehicle."""

    def __init__(self, plate_number, capacity):
        self._plate_number = plate_number
        self._capacity = capacity

    def get_plate_number(self):
        return self._plate_number

    def set_plate_number(self, plate_number):
        self._plate_number = plate_number

    def get_capacity(self):
        return self._capacity

    def set_capacity(self, capacity):
       if isinstance(capacity, int) and not isinstance(capacity, bool) and capacity > 0:
           self._capacity = capacity
       else:
           print("Invalid capacity.")
        if isinstance(capacity, int) and not isinstance(capacity, bool) and capacity > 0:
            self._capacity = capacity
        else:
            print("Invalid capacity.")

    
    @abstractmethod
    def compute_fare(self, distance_km):
        pass

    @abstractmethod
    def describe(self):
        pass


# ===== Jeepney class (Developer A) =====

class Jeepney(Vehicle):
    def __init__(self, plate_number, capacity, route):
        super().__init__(plate_number, capacity)
        self._route = route

    def get_route(self):
        return self._route

    def set_route(self, route):
        self._route = route

    def compute_fare(self, distance_km):
        if distance_km <= 4:
            return round(13.00, 2)
        return round(13.00 + (distance_km - 4) * 1.80, 2)

    def describe(self):
        return f"Jeepney {self._plate_number} | Route: {self._route}  Seats: {self._capacity}"

# ===== Tricycle class (Developer B) =====
class Tricycle(Vehicle):
    def __init__(self, plate_number, capacity, barangay):
        super().__init__(plate_number, capacity)
        self.__barangay = barangay

    def set_barangay(self, barangay):
        self.__barangay = barangay
    def get_barangay(self):
        return self.__barangay

    def compute_fare(self, distance_km):
        if distance_km <= 2:
           return 20.00
        else:
           return 20.00 + (distance_km - 2) * 5.00

    def describe(self):
        print(f"Tricycle [self.__plate_number] | Barangay: [self.__barangay] | Seats: [self.__capacity]")

# ===== Test code (Part 6 only) =====
