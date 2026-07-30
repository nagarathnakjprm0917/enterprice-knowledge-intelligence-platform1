from ekip.metadata.metadata_service import MetadataService

service = MetadataService()

print(service._detect_department("Leave_Policy.pdf"))

print(service._detect_department("Travel_Policy.pdf"))

print(service._detect_department("IT_Security.pdf"))

print(service._detect_department("Product_Manual.pdf"))

print(service._detect_department("Unknown.pdf"))