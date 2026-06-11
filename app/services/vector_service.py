from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
import os

embeddings = OpenAIEmbeddings()


def save_to_vector_db(documents):

    if os.path.exists("vector_db"):

        db = FAISS.load_local(
            "vector_db",
            embeddings,
            allow_dangerous_deserialization=True
        )

        db.add_documents(documents)

        db.save_local("vector_db")

    else:

        db = FAISS.from_documents(
            documents,
            embeddings
        )

        db.save_local("vector_db")


def load_vector_db():

    db = FAISS.load_local(
        "vector_db",
        embeddings,
        allow_dangerous_deserialization=True
    )

    return db