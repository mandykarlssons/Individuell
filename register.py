import csv
import json

from customer import PrivateCustomer, CompanyCustomer


COLUMNS = [
    "customer_type",
    "customer_id",
    "name",
    "email",
    "city",
    "personal_id",
    "org_number",
]


class DuplicateCustomerIdError(Exception):
    pass


def customer_to_row(customer):
    row = {
        "customer_id": customer.customer_id,
        "name": customer.name,
        "email": customer.email,
        "city": customer.city,
        "personal_id": "",
        "org_number": "",
    }

    if isinstance(customer, PrivateCustomer):
        row["customer_type"] = "privat"
        row["personal_id"] = customer.personal_id
    elif isinstance(customer, CompanyCustomer):
        row["customer_type"] = "företag"
        row["org_number"] = customer.org_number
    else:
        raise ValueError("Okänd kundtyp")

    return row


def row_to_customer(row):
    customer_type = row["customer_type"].strip().lower()

    if customer_type == "privat":
        return PrivateCustomer(
            row["customer_id"],
            row["name"],
            row["email"],
            row["city"],
            row["personal_id"],
        )

    if customer_type == "företag":
        return CompanyCustomer(
            row["customer_id"],
            row["name"],
            row["email"],
            row["city"],
            row["org_number"],
        )

    raise ValueError(f"Okänd kundtyp: {customer_type}")


class CustomerRegister:
    def __init__(self):
        self.customers = []

    def add_customer(self, customer):
        for existing in self.customers:
            if existing.customer_id == customer.customer_id:
                raise DuplicateCustomerIdError("Kund-id finns redan")

        self.customers.append(customer)

    def remove_customer(self, customer_id):
        for customer in self.customers:
            if customer.customer_id == customer_id:
                self.customers.remove(customer)
                return True
        return False

    def search_by_name(self, search_text):
        return [
            customer
            for customer in self.customers
            if search_text.lower() in customer.name.lower()
        ]

    def list_customers(self):
        return self.customers

    def filter_customers(self, city=None, customer_type=None):
        matches = []

        if customer_type:
            customer_type = customer_type.lower()
            if customer_type not in ("privat", "företag"):
                raise ValueError(
                    "Kundtypen ska vara privat eller företag"
                )

        for customer in self.customers:
            if city and customer.city.lower() != city.lower():
                continue

            if (
                customer_type == "privat"
                and not isinstance(customer, PrivateCustomer)
            ):
                continue

            if (
                customer_type == "företag"
                and not isinstance(customer, CompanyCustomer)
            ):
                continue

            matches.append(customer)

        return matches

    def _load_rows(self, rows):
        new_register = CustomerRegister()

        for row in rows:
            new_register.add_customer(row_to_customer(row))

        self.customers = new_register.customers

    def save_to_csv(self, filename):
        try:
            with open(
                filename, "w", newline="", encoding="utf-8"
            ) as file:
                writer = csv.DictWriter(file, fieldnames=COLUMNS)
                writer.writeheader()
                writer.writerows(
                    [
                        customer_to_row(customer)
                        for customer in self.customers
                    ]
                )
        except (OSError, csv.Error, ValueError) as error:
            print(f"Kunde inte spara CSV-filen: {error}")

    def load_from_csv(self, filename):
        try:
            with open(
                filename, "r", newline="", encoding="utf-8"
            ) as file:
                reader = csv.DictReader(file)

                if (
                    not reader.fieldnames
                    or "customer_type" not in reader.fieldnames
                ):
                    raise ValueError(
                        "CSV-filen saknar rubrik eller kundtyp"
                    )

                self._load_rows(reader)

        except FileNotFoundError:
            print(f"CSV-filen {filename} hittades inte.")
        except (
            OSError,
            csv.Error,
            KeyError,
            AttributeError,
            TypeError,
            ValueError,
            DuplicateCustomerIdError,
        ) as error:
            print(f"Kunde inte läsa CSV-filen: {error}")

    def save_to_json(self, filename):
        try:
            rows = [
                customer_to_row(customer)
                for customer in self.customers
            ]

            with open(filename, "w", encoding="utf-8") as file:
                json.dump(rows, file, ensure_ascii=False, indent=2)

        except (OSError, TypeError, ValueError) as error:
            print(f"Kunde inte spara JSON-filen: {error}")

    def load_from_json(self, filename):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                rows = json.load(file)

            if not isinstance(rows, list):
                raise ValueError(
                    "JSON-filen ska innehålla en lista"
                )

            self._load_rows(rows)

        except FileNotFoundError:
            print(f"JSON-filen {filename} hittades inte.")
        except (
            OSError,
            KeyError,
            AttributeError,
            TypeError,
            ValueError,
            DuplicateCustomerIdError,
        ) as error:
            print(f"Kunde inte läsa JSON-filen: {error}")