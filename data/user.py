from data.common import URLs

# Вычисляем URL сразу при импорте
_USER_CREATE_FULL_URL = URLs.API_URL + "/auth/register"

class UserAPIData:
    USER_CREATE_URL = ("POST", _USER_CREATE_FULL_URL)