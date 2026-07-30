from ekip.utils.validators import validate_file

try:
    validate_file("README.md")
except Exception as e:
    print(e)