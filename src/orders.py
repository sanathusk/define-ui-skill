class Order:
    def __init__(self, id, items):
        self.id = id
        self.items = items
        self.status = "ACTIVE"

    def cancel_entire_order(self):
        # Only supports cancelling the entire order.
        # Partial cancellation of individual items is NOT supported.
        self.status = "CANCELLED"
