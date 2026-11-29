class Product:

    def __init__(
        self,
        id,
        name,
        brand,
        description,
        image,
        price,
        discount,
        stock,
        color,
        size,
        gender,
        occasion,
        rating,
        category_id,
        created_at
    ):

        self.id = id
        self.name = name
        self.brand = brand
        self.description = description
        self.image = image
        self.price = price
        self.discount = discount
        self.stock = stock
        self.color = color
        self.size = size
        self.gender = gender
        self.occasion = occasion
        self.rating = rating
        self.category_id = category_id
        self.created_at = created_at


    def to_dict(self):

        return {

            "id": self.id,
            "name": self.name,
            "brand": self.brand,
            "description": self.description,
            "image": self.image,
            "price": self.price,
            "discount": self.discount,
            "stock": self.stock,
            "color": self.color,
            "size": self.size,
            "gender": self.gender,
            "occasion": self.occasion,
            "rating": self.rating,
            "category_id": self.category_id,
            "created_at": str(self.created_at)

        }


    def __repr__(self):

        return f"<Product {self.name}>"