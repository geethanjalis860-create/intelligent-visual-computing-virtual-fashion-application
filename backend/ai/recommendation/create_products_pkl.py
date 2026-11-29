import pickle
import os


products = [

    {
        "id": 1,
        "name": "Black T Shirt",
        "brand": "Nike",
        "description": "Cotton black t-shirt",
        "price": 799,
        "color": "Black",
        "category": "T-Shirt"
    },

    {
        "id": 2,
        "name": "Blue Denim Jeans",
        "brand": "Levis",
        "description": "Slim fit denim jeans",
        "price": 1499,
        "color": "Blue",
        "category": "Jeans"
    },

    {
        "id": 3,
        "name": "White Hoodie",
        "brand": "Puma",
        "description": "Winter hoodie",
        "price": 1999,
        "color": "White",
        "category": "Hoodie"
    },

    {
        "id": 4,
        "name": "Red Party Dress",
        "brand": "Zara",
        "description": "Party wear dress",
        "price": 2999,
        "color": "Red",
        "category": "Dress"
    }

]


path = os.path.join(
    os.path.dirname(__file__),
    "products.pkl"
)


with open(path, "wb") as file:
    pickle.dump(products, file)


print("products.pkl created successfully")
print(path)