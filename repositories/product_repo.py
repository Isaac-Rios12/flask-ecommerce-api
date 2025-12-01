from db.models.product import Product
from db.manager import db
from sqlalchemy.exc import IntegrityError

from sqlalchemy import select

from exceptions.product_exceptions import (
    ProductRepositoryError,
    ProductNotFoundError,
    ProductCreationError,
    ProductValidationError
)
class ProductRepository:
    def __init__(self):
        self.product_table = Product

    def _format_product(self, product):
        return{
            "id": product.id,
            "sku": product.sku,
            "name": product.name,
            "description": product.description,
            "price": float(product.price),
            "stock": product.stock
        }
    
def create_product(self, name, description, price, stock):
    print(" create_product called")

    try:
        if not isinstance(price, (int, float)):
            raise ProductValidationError("Price must be numeric.")

        if not isinstance(stock, int):
            raise ProductValidationError("Stock must be integer.")

        with db.get_session() as session:
            with session.begin():
                print("  Getting last SKU...")
                last_sku = session.execute(
                    select(Product.sku).order_by(Product.id.desc()).limit(1)
                ).scalar()

                new_number = int(last_sku.split("-")[1]) + 1 if last_sku else 1
                new_sku = f"PROD-{new_number:04d}"

                print(f"  Creating product with SKU {new_sku}")

                new_product = Product(
                    sku=new_sku,
                    name=name,
                    description=description,
                    price=price,
                    stock=stock
                )

                session.add(new_product)
                session.flush()

                print("  Product created.")
                return self._format_product(new_product)

    except Exception as e:
        print("  ERROR in create_product:", e)
        raise


def get_products_by_name(self, name):
    print(f" get_products_by_name: {name}")

    with db.get_session() as session:
        products = session.query(Product).filter_by(name=name).all()
        print(f"  Found {len(products)} products")
        return [self._format_product(p) for p in products] if products else []


def get_product_by_id(self, product_id):
    print(f"→ get_product_by_id: {product_id}")

    try:
        with db.get_session() as session:
            product = session.get(Product, product_id)
            if not product:
                print("  Product not found")
                raise ProductNotFoundError(f"Product with ID {product_id} not found")

            return self._format_product(product)

    except Exception as e:
        print("  ERROR in get_product_by_id:", e)
        raise


def get_all_products(self):
    print(" get_all_products")

    try:
        with db.get_session() as session:
            products = session.execute(select(Product)).scalars().all()
            print(f"  Found {len(products)} products")

            if not products:
                raise ProductNotFoundError("No products found")

            return [self._format_product(p) for p in products]

    except Exception as e:
        print("  ERROR in get_all_products:", e)
        raise


def update_product_price(self, product_id, new_price):
    print(f"update_product_price id={product_id} price={new_price}")

    try:
        with db.get_session() as session:
            product = session.get(Product, product_id)

            if not product:
                print("  Product not found")
                raise ProductNotFoundError(f"Product with ID {product_id} not found")

            product.price = new_price
            session.flush()
            print("  Price updated")
            return self._format_product(product)

    except Exception as e:
        print("  ERROR in update_product_price:", e)
        raise


def delete_product(self, product_id):
    print(f" delete_product: {product_id}")

    try:
        with db.get_session() as session:
            product = session.get(Product, product_id)
            if not product:
                print("  Product not found")
                raise ProductNotFoundError(f"Product with ID {product_id} not found")

            session.delete(product)
            print("  Product deleted")

    except Exception as e:
        print("  ERROR in delete_product:", e)
        raise
