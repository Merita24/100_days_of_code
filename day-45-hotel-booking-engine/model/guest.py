class Guest:
    def __init__(self,guest_id,full_name,email,phone_number):
        if guest_id<=0:
            raise ValueError("Guest ID must be greater than zero.")
        if not full_name.strip():
            raise ValueError("Full name cannot be empty.")
        if not email or "@" not in email or "." not in email:
            raise ValueError("Invalid email format.")
        if not phone_number.strip():
            raise ValueError("Phone number cannot be empty.")
        self._guest_id = guest_id
        self._full_name = full_name
        self._email = email
        self._phone_number = phone_number


    @property
    def guest_id(self):
        return self._guest_id


    @property
    def full_name(self):
        return self._full_name

    @property
    def email(self):
        return self._email

    @property
    def phone_number(self):
        return self._phone_number

    def __str__(self):
        return f"Guest ID:{self.guest_id},Full Name:{self.full_name},Email:{self.email},Phone Number:{self.phone_number}"



