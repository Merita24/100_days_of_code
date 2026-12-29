class Rooms:
    def __init__(self,room_number,room_type,price,capacity):

        if room_number <=0:
            raise ValueError("Room number must be greater than zero.")
        if price <=0:
            raise ValueError("Price must be greater than zero")
        if capacity < 1:
            raise ValueError("Capacity must be at least 1")
        self._room_number = room_number
        self._room_type = room_type
        self._price = price
        self._capacity = capacity

    @property
    def room_number(self):
        return self._room_number

    @property
    def room_type(self):
        return self._room_type

    @property
    def price(self):
        return self._price

    @property
    def capacity(self):
        return self._capacity

    def __str__(self):
        return f"Room Number:{self.room_number},room type:{self.room_type},price:{self.price},capacity:{self.capacity}"
