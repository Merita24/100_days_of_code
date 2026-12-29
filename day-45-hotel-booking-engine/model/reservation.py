from datetime import datetime
from model.rooms import Rooms
from model.guest import Guest

class Reservation:
    def __init__(self,reservation_id,guest,room,check_in_date,check_out_date):
        if reservation_id <= 0:
            raise ValueError("Reservation ID must be greater than zero.")
        if not isinstance(guest, Guest):
            raise TypeError("Invalid guest object.")
        if not isinstance(room, Rooms):
            raise TypeError("Invalid room object.")
        if not isinstance(check_in_date, datetime):
            raise TypeError("Check-in date must be a datetime object.")
        if not isinstance(check_out_date, datetime):
            raise TypeError("Check-out date must be a datetime object.")
        if check_out_date.date() <= check_in_date.date():
            raise ValueError("Check-out date must be after check-in date.")
        
        self._reservation_id = reservation_id
        self._guest = guest
        self._room = room
        self._check_in_date = check_in_date
        self._check_out_date = check_out_date
        self._status="Confirmed"


    @property
    def reservation_id(self):
        return self._reservation_id

    @property
    def guest(self):
        return self._guest

    @property
    def room(self):
        return self._room

    @property
    def check_in_date(self):
        return self._check_in_date

    @property
    def check_out_date(self):
        return self._check_out_date

    @property
    def status(self):
        return self._status

    def get_duration(self):
        return (self._check_out_date - self._check_in_date).days


    def calculate_total_cost(self):
        duration=self.get_duration()
        return duration*self._room.price

    def __str__(self):
        return f"Reservation ID:{self._reservation_id}|Guest:{self._guest.full_name}|Room Number:{self._room.room_number}|Check-in Date:{self._check_in_date.strftime('%Y-%m-%d')},Check-out Date:{self._check_out_date.strftime('%Y-%m-%d')},Status:{self._status}"
