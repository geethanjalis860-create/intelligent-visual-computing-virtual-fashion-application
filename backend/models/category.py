class Category:

    def __init__(
        self,
        id=None,
        name=None,
        image=None,
        description=None,
        created_at=None
    ):

        self.id = id
        self.name = name
        self.image = image
        self.description = description
        self.created_at = created_at



    def to_dict(self):

        return {

            "id": self.id,
            "name": self.name,
            "image": self.image,
            "description": self.description,
            "created_at": str(self.created_at)

        }



    def __repr__(self):

        return f"<Category {self.name}>"