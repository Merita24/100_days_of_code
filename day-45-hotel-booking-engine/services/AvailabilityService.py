class AvailabilityService:
    def __init__(self,reservations):
        self._reservations=reservations


    def is_room_available(self,room,check_in_date,check_out_date):
        for reservation in self._reservations:
            if reservation.room.room_number==room.room_number:
                if reservation.status=="Confirmed":
                    if (check_in_date<reservation.check_out_date and check_out_date>reservation.check_in_date):
                        return False
        return True
