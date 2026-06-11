from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from app.services.vector_service import load_vector_db

llm = ChatOpenAI(
    model="gpt-4o-mini"
)


def search_candidates(query: str):

    db = load_vector_db()

    results = db.similarity_search_with_score(
        query,
        k=10
    )

    print("Total vectors:", db.index.ntotal)

    for doc, score in results:
        print("\n" + "=" * 50)
        print("Score:", score)
        print("Filename:", doc.metadata["filename"])
        print(doc.page_content[:200])

    candidate_data = {}

    for doc, score in results:

        filename = doc.metadata["filename"]

        if (
            filename not in candidate_data
            or score < candidate_data[filename]["score"]
        ):
            candidate_data[filename] = {
                "score": float(score),
                "matched_chunk": doc.page_content
            }

    response = []

    for filename, data in candidate_data.items():

        prompt = ChatPromptTemplate.from_template(
            """
            You are an expert recruiter.

            Job Requirement:
            {query}

            Candidate Resume Information:
            {context}

            Explain:
            1. Why the candidate matches.
            2. Relevant skills.
            3. Give a recommendation.

            Keep it concise.
            """
        )

        formatted_prompt = prompt.invoke(
            {
                "query": query,
                "context": data["matched_chunk"]
            }
        )

        ai_response = llm.invoke(formatted_prompt)

        response.append(
            {
                "filename": filename,
                "score": float(data["score"]),
                "explanation": ai_response.content
            }
        )

    response.sort(
        key=lambda x: x["score"]
    )

    return response