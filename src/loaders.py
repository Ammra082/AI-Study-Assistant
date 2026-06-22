from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, UnstructuredWordDocumentLoader

def load_documents(data_folder="data"):
    """
    Loads documents from a specified folder.
    Args:
        data_folder (str): The path to the folder containing documents to load (default is "data").
    Returns:
        list: A list of loaded documents.
    """
    all_docs = []
    path = Path(data_folder)
    
    if not path.exists():
        print(f"⚠️ Folder '{data_folder}' not found.")
        return []

    for file_path in path.glob("*"):
        if file_path.suffix.lower() == ".pdf":
            loader = PyPDFLoader(str(file_path))
            all_docs.extend(loader.load())
        elif file_path.suffix.lower() in [".docx", ".doc"]:
            loader = UnstructuredWordDocumentLoader(str(file_path))
            all_docs.extend(loader.load())

    return all_docs