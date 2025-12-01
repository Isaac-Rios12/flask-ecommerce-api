

class UserRepositoryError(Exception):
    pass
class UserNotFoundError(UserRepositoryError):
    pass
class UserCreationError(UserRepositoryError):
    pass

