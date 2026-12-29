from services.AvailabilityService import AvailabilityService
from model.reservation import Reservation
from repositories.reservation_repository import InMemoryReservationRepository


class BookingService:
    def __init__(self, repository=None):
        self._repository = repository or InMemoryReservationRepository()
        self._next_reservation_id = 1

        self._availability_service = AvailabilityService(
        self._repository
    )


    def create_reservation(self,guest,room,check_in_date,check_out_date):
        if not self._availability_service.is_room_available(room,check_in_date,check_out_date):
            raise ValueError("Room is not available for the selected dates.")
        reservation = Reservation(self._next_reservation_id,guest,room,check_in_date,check_out_date)
        self._repository.add(reservation)
        self._next_reservation_id += 1
        return reservation


    def get_reservations(self,reservation_id):
         return self._repository.get_by_id(reservation_id)


    def cancel_reservation(self, reservation_id):
        reservation = self.get_reservation(reservation_id)

        if reservation.status == "Cancelled":
            raise ValueError("Reservation is already cancelled.")

        reservation.cancel_reservation()
        self._repository.update(reservation)
