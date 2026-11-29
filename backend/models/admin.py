class Admin:

    def __init__(
        self,
        id=None,
        full_name=None,
        email=None,
        password=None,
        role="Admin",
        created_at=None
    ):

        self.id = id
        self.full_name = full_name
        self.email = email
        self.password = password
        self.role = role
        self.created_at = created_at



    def to_dict(self):

        return {

            "id": self.id,
            "full_name": self.full_name,
            "email": self.email,
            "role": self.role,
            "created_at": str(self.created_at)

        }



    def __repr__(self):

        return f"<Admin {self.full_name}>"