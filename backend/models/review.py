class Review:

    def __init__(
        self,
        id=None,
        user_id=None,
        product_id=None,
        rating=None,
        review=None,
        created_at=None
    ):

        self.id = id
        self.user_id = user_id
        self.product_id = product_id
        self.rating = rating
        self.review = review
        self.created_at = created_at



    def to_dict(self):

        return {

            "id": self.id,
            "user_id": self.user_id,
            "product_id": self.product_id,
            "rating": self.rating,
            "review": self.review,
            "created_at": str(self.created_at)

        }



    def __repr__(self):

        return f"<Review {self.id}>"