from abc import ABC, abstractmethod


class ReservationRepository(ABC):

    @abstractmethod
    def add(self, reservation):
        pass

    @abstractmethod
    def get_by_id(self, reservation_id):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def update(self, reservation):
        pass




class InMemoryReservationRepository(ReservationRepository):
    def __init__(self):
        self._reservations = []
        self._next_reservation_id = 1

    def add(self, reservation):
        self._reservations.append(reservation)

    def get_by_id(self, reservation_id):
        for reservation in self._reservations:
            if reservation.reservation_id == reservation_id:
                return reservation
        raise ValueError("Reservation not found.")

    def get_all(self):
        return self._reservations.copy()

    def update(self, reservation):
        for i, res in enumerate(self._reservations):
            if res.reservation_id == reservation.reservation_id:
                self._reservations[i] = reservation
                return
        raise ValueError("Reservation not found.")