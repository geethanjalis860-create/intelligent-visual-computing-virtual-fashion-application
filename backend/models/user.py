class User:

    def __init__(
        self,
        id=None,
        fullname=None,
        email=None,
        password=None,
        phone=None,
        address=None,
        gender=None,
        role=None
    ):

        self.id = id
        self.fullname = fullname
        self.email = email
        self.password = password
        self.phone = phone
        self.address = address
        self.gender = gender
        self.role = role


    def to_dict(self):

        return {

            "id": self.id,
            "fullname": self.fullname,
            "email": self.email,
            "phone": self.phone,
            "address": self.address,
            "gender": self.gender,
            "role": self.role

        }


    def __repr__(self):

        return f"<User {self.fullname}>"