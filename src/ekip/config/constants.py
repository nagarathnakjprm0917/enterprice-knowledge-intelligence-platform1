"""
Application-wide constants.

These values are static and are not expected to change
between environments.
"""

# =====================================================
# Application
# =====================================================

APP_AUTHOR = "Nagarathna"

# =====================================================
# Supported Documents
# =====================================================

SUPPORTED_EXTENSIONS = [
    ".pdf",
]

# =====================================================
# Chunking
# =====================================================

DEFAULT_CHUNK_SIZE = 1000
DEFAULT_CHUNK_OVERLAP = 200

# =====================================================
# Vector Store
# =====================================================

VECTOR_INDEX_NAME = "ekip_index"

# =====================================================
# Logging
# =====================================================

LOGGER_NAME = "ekip"

# =====================================================
# Department Mapping
# =====================================================

DEPARTMENT_MAPPING = {
    "leave": "HR",
    "employee": "HR",
    "insurance": "HR",

    "travel": "Finance",

    "security": "IT",

    "project": "Engineering",

    "product": "Product"
}

# =====================================================
# Document Type Mapping
# =====================================================

DOCUMENT_TYPE_MAPPING = {
    "policy": "Policy",
    "handbook": "Handbook",
    "manual": "Manual",
    "guide": "Guide",
    "project": "Project Document",
    "architecture": "Architecture Document",
    "contract": "Contract",
    "invoice": "Invoice",
    "report": "Report",
    "minutes": "Meeting Minutes"
}