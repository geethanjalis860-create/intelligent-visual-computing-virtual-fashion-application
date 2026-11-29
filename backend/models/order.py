class Order:

    def __init__(
        self,
        id=None,
        user_id=None,
        product_id=None,
        quantity=1,
        total_price=None,
        payment_method=None,
        payment_status="Pending",
        order_status="Processing",
        shipping_address=None,
        ordered_at=None
    ):

        self.id = id
        self.user_id = user_id
        self.product_id = product_id
        self.quantity = quantity
        self.total_price = total_price
        self.payment_method = payment_method
        self.payment_status = payment_status
        self.order_status = order_status
        self.shipping_address = shipping_address
        self.ordered_at = ordered_at



    def to_dict(self):

        return {

            "id": self.id,
            "user_id": self.user_id,
            "product_id": self.product_id,
            "quantity": self.quantity,
            "total_price": self.total_price,
            "payment_method": self.payment_method,
            "payment_status": self.payment_status,
            "order_status": self.order_status,
            "shipping_address": self.shipping_address,
            "ordered_at": str(self.ordered_at)

        }



    def __repr__(self):

        return f"<Order {self.id}>"