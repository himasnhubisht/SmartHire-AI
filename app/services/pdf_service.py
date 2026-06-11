from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


def extract_and_chunk(path: str, filename: str):

    loader = PyPDFLoader(path)

    docs = loader.load()

    full_content = "\n".join(
        doc.page_content
        for doc in docs
    )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_text(full_content)

    documents = []

    for chunk in chunks:

        document = Document(
            page_content=chunk,
            metadata={
                "filename": filename
            }
        )

        documents.append(document)

    return documents