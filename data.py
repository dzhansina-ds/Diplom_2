class TestData:
    invalid_email = '13ninja442@yandex.ru'
    invalid_password = 'Mix12x34'
    invalid_hash = '112233'

class TestAnswer:
    SUCCESS_TEXT = True
    BUSY_USERNAME = "User already exists"
    USER_INCOMPLETE_DATA = "Email, password and name are required fields"
    USER_INVALID_DATA = "email or password are incorrect"
    ORDER_WITHOUT_INGREDIENTS = "Ingredient ids must be provided"