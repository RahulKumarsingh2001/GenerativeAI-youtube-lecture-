from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from llm_client import get_llm_response
import numpy as np


print('---- simple RAG ----')
print("Type 'exit' to quit the program.")


# step1: Internal knowledge base
documents = [
    "The company name is xyz company.",
    "Company policy provide 20 days of paid leave per year.",
    "The company provide hybrid work envorment of 3 days in office and 2 days remote work.",
    "Employee recive health insurance and performance bonus based on their performance.",
    "This are company's focus areas: AI, ML, and Data Science.",
    "Seniour HR name is John Deo and there email is john.deo@xyz.com",
]


# step2: Create embeddings
vectorizer = TfidfVectorizer()
doc_embeddings = vectorizer.fit_transform(documents)


# step3: Retrieval functions
def retrieve(query, top_k=2):
    query_vec = vectorizer.transform([query])
    similarities = cosine_similarity(query_vec, doc_embeddings)[0]
    top_indices = np.argsort(similarities)[::-1][:top_k]
    return [documents[i] for i in top_indices]
    
    
    
    
# step4: chat loop
while True:
    user_input = input("User: ")
    if user_input.lower() == 'exit':
        break

    # Retrieve relevant documents
    retrieved_docs = retrieve(user_input)
    context = " ".join(retrieved_docs)
    
    # step5: Agument prompt
    message = [
        {
            "role": "system",
            "content": "Answer only based on context we provided. if you don't know the answer, say 'I don't know'."
        },
        {
            "role": "user",
            "content": f"""
            context: {context}
            Question: {user_input}
            """
        }
    ]

    # Generate response using LLM
    response = get_llm_response(message)
    print(f"AI: {response}")    