class Wishlist:

    def __init__(
        self,
        id=None,
        user_id=None,
        product_id=None,
        created_at=None
    ):

        self.id = id
        self.user_id = user_id
        self.product_id = product_id
        self.created_at = created_at


    def to_dict(self):

        return {

            "id": self.id,
            "user_id": self.user_id,
            "product_id": self.product_id,
            "created_at": str(self.created_at)

        }


    def __repr__(self):

        return f"<Wishlist {self.id}>"