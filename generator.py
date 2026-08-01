from faker import Faker

class Generator:
    def generate_random_email(self):
        fake = Faker()
        login = fake.user_name()
        email=f"{login}@yandex.ru"
        return email

    def generate_random_password(self):
        fake = Faker()
        password = fake.password()
        return password

    def generate_random_name(self):
        fake = Faker()
        name = fake.user_name()
        return name