from customer import CompanyCustomer, PrivateCustomer
from register import CustomerRegister, DuplicateCustomerIdError


def main():
    register = CustomerRegister()

    while True:
        print("Kundregister")
        print("1. Visa alla kunder")
        print("2. Lägg till kund")
        print("3. Sök på namn")
        print("4. Ta bort kund")
        print("5. Spara till CSV")
        print("6. Läs in från CSV")
        print("7. Spara till JSON")
        print("8. Läs in från JSON")
        print("9. Filtrera på stad och kundtyp")
        print("0. Avsluta")

        choice = input("Välj: ")

        if choice == "1":
            customers = register.list_customers()

            if not customers:
                print("Registret är tomt.")
            else:
                for customer in customers:
                    print(customer)

        elif choice == "2":
            customer_type = input("Kundtyp (privat/företag): ").strip().lower()
            customer_id = input("Kund-id: ")
            name = input("Namn: ")
            email = input("E-post: ")
            city = input("Stad: ")

            try:
                if customer_type == "privat":
                    personal_id = input("Personnummer: ")
                    customer = PrivateCustomer(
                        customer_id, name, email, city, personal_id
                    )
                
                elif customer_type == "företag":
                    org_number = input("Organisationsnummer: ")
                    customer = CompanyCustomer(
                        customer_id, name, email, city, org_number
                    )

                else:
                    print("Välj privat eller företag.")
                    continue

                register.add_customer(customer)
                print("Kunden har lagts till.")

            except (ValueError, DuplicateCustomerIdError) as error:
                print(f"Kunde inte lägga till kunden: {error}")
        
        elif choice == "3":
            search_text = input("Sök efter namn: ")
            matches = register.search_by_name(search_text)

            if not matches:
                print("Inga kunder hittades.")

            else:
                for customer in matches:
                    print(customer)

        elif choice == "4":
            customer_id = input("Kund-id att ta bort: ")

            if register.remove_customer(customer_id):
                print("Kunden har tagits bort.")

            else:
                print("Kund-id hittades inte.")

        elif choice == "5":
            register.save_to_csv("customers.csv")

        elif choice == "6":
            register.load_from_csv("customers.csv")    

        elif choice == "7":
            register.save_to_json("customers.json")

        elif choice == "8":
            register.load_from_json("customers.json")

        elif choice == "9":
            city = input("Stad (Enter för alla): ").strip()
            customer_type = input("Typ, privat/företag (Enter för alla):").strip().lower()

            try:
                matches = register.filter_customers(
                    city or None,
                    customer_type or None,
                )

                if not matches:
                    print("Inga kunder hittades.")

                else:
                    for customer in matches:
                        print(customer)
            
            except ValueError as error:
                print(error)

        elif choice == "0":
            break

        else:
            print("Ogiltigt val.")


if __name__ == "__main__":
    main()