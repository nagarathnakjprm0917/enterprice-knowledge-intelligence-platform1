import json
from pathlib import Path
from typing import List, Dict

from ekip.logger.logging import logger

class DocumentRegistry:
    """
    Handles the enterprise document manifest.
    """
    def __init__(self):

        self.manifest_path = Path( "data/registry/document_manifest.json")
        self.manifest_path.parent.mkdir(parents=True,exist_ok=True)
        if not self.manifest_path.exists():
            self.manifest_path.write_text("[]",encoding="utf-8")
    def load_manifest(self) -> List[Dict]:
        """
        Load all registered documents from the manifest.
        """

        logger.info("Loading document manifest...")

        with open(self.manifest_path,"r",encoding="utf-8") as file: 
            manifest = json.load(file)
        logger.info(f"Loaded {len(manifest)} document(s).")

        return manifest
    
    def save_manifest(self, manifest: List[Dict]) -> None:
        """
        Save the document manifest to disk.
        """

        logger.info("Saving document manifest...")

        with open(self.manifest_path,"w",encoding="utf-8") as file:

            json.dump( manifest,file,indent=4,ensure_ascii=False)

        logger.info(f"Saved {len(manifest)} document(s).")

    def document_exists(self,document_name: str) -> bool:
        """
        Check whether a document is already registered.
        """

        manifest = self.load_manifest()

        for document in manifest:

            if document["document_name"] == document_name:

                return True

        return False
    
    def register_document(self,document_metadata: Dict) -> None:
        """
        Register a processed document.
        """
        logger.info(f"Registering {document_metadata['document_name']}")
        if self.document_exists(document_metadata["document_name"]):
            logger.warning(f"{document_metadata['document_name']} already exists.")
            return
        manifest = self.load_manifest()
        manifest.append(document_metadata)
        self.save_manifest(manifest)
        logger.info(f"{document_metadata['document_name']} registered successfully.")
    
    def get_documents(self) -> List[Dict]:
        """
        Return all registered documents.
        """

        logger.info("Fetching registered documents.")

        return self.load_manifest()