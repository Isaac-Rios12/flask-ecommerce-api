class CartRepositoryError(Exception):
    """Base class for all cart-related errors."""
    pass

class CartCreationError(CartRepositoryError):
    """Raised when the cart cannot be created."""
    pass

class CartNotFoundError(CartRepositoryError):
    """Raised when a requested cart does not exist."""
    pass

class ItemNotInCartError(CartRepositoryError):
    """Raised when attempting to remove or update an item not in the cart."""
    pass

class InsufficientStockError(CartRepositoryError):
    """Raised when stock is insufficient for the requested operation."""
    pass

class InvalidCartIdentifierError(CartRepositoryError):
    """Raised when an invalid cart ID or identifier is provided."""
    pass