class ProductRepositoryError(Exception):
    """Base class for product repository errors."""
    pass

class ProductNotFoundError(ProductRepositoryError):
    """Raised when a product is not found."""
    pass

class ProductCreationError(ProductRepositoryError):
    """Raised when a product cannot be created."""
    pass

class ProductValidationError(Exception):
    """Raised when product input validation fails."""
    pass