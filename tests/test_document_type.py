from ekip.metadata.metadata_service import MetadataService

service = MetadataService()

print(service._detect_document_type("Leave_Policy.pdf"))

print(service._detect_document_type("Employee_Handbook.pdf"))

print(service._detect_document_type("Product_Manual.pdf"))

print(service._detect_document_type("Project_Architecture.pdf"))

print(service._detect_document_type("Meeting_Minutes.pdf"))

print(service._detect_document_type("Unknown.pdf"))