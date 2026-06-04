import re

class InvalidFieldError(Exception):

    def __init__(self,field_name,value):
        self.field_name = field_name
        self.value = value

    def __str__(self):
        return f"Invalid {self.field_name} : {self.value}"


def validate_email(email):
    res = re.match(r"^[a-zA-Z0-9._]+@[a-zA-Z]+\.[a-zA-Z]{2,5}$",email)
    if(res):
        return True

    raise InvalidFieldError("Email",email)



def validate_phone(phone):
    res = re.match(r"^[6-9][0-9]{9}$",phone)
    if(res):
        return True

    raise InvalidFieldError("Phone",phone)



def validate_usn(usn):
    res = re.match(r"^25MCA\d{3}$",usn)
    if(res):
        return True

    raise InvalidFieldError("USN",usn)