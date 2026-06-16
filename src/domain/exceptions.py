class DomainError(Exception):
    pass


class InvalidTimeSlotError(DomainError):
    pass


class InvalidBookingSlotError(DomainError):
    pass


class BookingOverlapError(DomainError):
    pass


class UserAccessError(DomainError):
    pass


class BookingNotFoundError(DomainError):
    pass


class RoomNotFoundError(DomainError):
    pass


class UserNotFoundError(DomainError):
    pass


class UserAlreadyExistsError(DomainError):
    pass
