from pathlib import Path
from typing import List

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document

from ekip.logger.logging import logger
from ekip.exceptions.custom_exception import EKIPException
from ekip.utils.validators import validate_file


class PDFLoaderService:
    """
    Service responsible for loading PDF documents.
    """

    def load_pdf(self, file_path: str) -> List[Document]:
        """
        Load a single PDF.
        """

        try:
            logger.info(f"Loading PDF: {file_path}")

            validate_file(file_path)

            loader = PyPDFLoader(file_path)

            documents = loader.load()

            for document in documents:

                source = document.metadata.get(
                    "source",
                    file_path,
                )

                page = document.metadata.get("page",0,)

                document.metadata.update(
                    {
                        "source": source,
                        "page_number": page + 1,
                        "file_name": Path(source).name,
                    }
                )

            logger.info(f"Loaded {len(documents)} pages.")

            return documents

        except Exception as e:
            logger.exception(str(e))
            raise EKIPException(f"Unable to load PDF: {file_path}") from e

    def load_directory(self, directory_path: str) -> List[Document]:
        """
        Load every PDF inside a directory.
        """

        all_documents = []

        directory = Path(directory_path)

        pdf_files = sorted(directory.glob("*.pdf"))

        logger.info(f"Found {len(pdf_files)} PDF(s).")

        for pdf in pdf_files:

            documents = self.load_pdf(str(pdf))

            all_documents.extend(documents)

        logger.info(
            f"Total documents loaded: {len(all_documents)}"
        )

        return all_documents