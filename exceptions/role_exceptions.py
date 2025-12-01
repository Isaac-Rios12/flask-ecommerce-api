



class RoleRepositoryError(Exception):
    pass
class RoleNotFoundError(RoleRepositoryError):
    pass
class RoleCreationError(RoleRepositoryError):
    pass
