from ekip.exceptions.custom_exception import EKIPException


try:
    raise EKIPException("PDF could not be loaded.")
except EKIPException as e:
    print(e)