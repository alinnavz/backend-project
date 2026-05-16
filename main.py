products = [
    {
        "id": 1,
        "name": "IPhone 15 Pro",
        "price": 1200,
        "brand": "Apple",
        "category": "Smartphones",
        "stock": 50  
    },
    {
        "id": 2,
        "name": "Samsung Galaxy S23",
        "price": 1000,
        "brand": "Samsung",
        "category": "Smartphones",
        "stock": 30  
    },
    {
        "id": 3,
        "name": "AirPods Pro",
        "price": 700,
        "brand": "Apple",
        "category": "Headphones",
        "stock": 20  
    }
]

products.append({
    "id": 4,
    "name": "Asus Laptop",
    "price": 1500,
    "brand": "Asus",
    "category": "Laptops",
    "stock": 15  
})

    
    
def get_product_by_id(product_id):
    for product in products:
        if product['id'] == product_id:
            return product
    return None

def delete_product(product_id):
    for product in products:
        if product['id'] == product_id:
            products.remove(product)
            break

def update_product(product_id, updated_info):
    for product in products:
        if product['id'] == product_id:
            product.update(updated_info)
            break

def add_product(new_product):
    products.append(new_product)
    return new_product