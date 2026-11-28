from faker import Faker

fake = Faker()


def generate_product_payload() -> dict:
    return {
        "title": f"{fake.word().capitalize()} {fake.word().capitalize()}",
        "description": fake.sentence(nb_words=10),
        "category": fake.random_element(elements=("smartphones", "laptops", "fragrances", "groceries")),
        "price": round(fake.pyfloat(left_digits=3, right_digits=2, positive=True, min_value=10, max_value=999), 2),
        "stock": fake.random_int(min=1, max=100),
        "brand": fake.company()
    }
