class Customer:
    def __init__(self, customer_id, name, email, city):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Namnet får inte vara tomt.")

        self.customer_id = customer_id
        self.name = name.strip()
        self.email = email
        self.city = city

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        text = value.strip() if isinstance(value, str) else ""
        delar = text.split("@")

        if len(delar) != 2 or not delar[0] or not delar[1]:
            raise ValueError(f"Ogiltig e-post {value!r}")

        self._email = text

    def label(self):
        return "Övrig kund"

    def __str__(self):
        return f"Kund-ID: {self.customer_id}, Namn: {self.name}"


class PrivateCustomer(Customer):
    def __init__(self, customer_id, name, email, city, personal_id):
        super().__init__(customer_id, name, email, city)
        self.personal_id = personal_id

    def label(self):
        return "Privatkund"


class CompanyCustomer(Customer):
    def __init__(self, customer_id, name, email, city, org_number):
        super().__init__(customer_id, name, email, city)
        self.org_number = org_number

    def label(self):
        return "Företagskund"