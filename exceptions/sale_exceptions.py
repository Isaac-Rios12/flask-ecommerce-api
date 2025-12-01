

class SaleRepositoryError(Exception):
    pass
class SaleNotFoundError(SaleRepositoryError):
    pass
class SaleCreationError(SaleRepositoryError):
    pass
