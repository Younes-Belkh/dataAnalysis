# rag_hotel.py
import pandas as pd
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings, OllamaLLM
# We now import from the 'classic' package to fix the error
from langchain_classic.chains import RetrievalQA 

# --- 1. Load Your Data ---
print("Loading data...")
loader = CSVLoader(
    file_path="PYproperties.csv", 
    encoding="utf-8-sig"
)
documents = loader.load()

# --- 2. Create Embeddings and a Vector Store ---
print("Creating embeddings and building the vector store... (This may take a moment)")
embeddings = OllamaEmbeddings(model="nomic-embed-text")
vectorstore = FAISS.from_documents(documents, embeddings)

# --- 3. Connect to Your Local Language Model ---
llm = OllamaLLM(model="phi3:mini")

# --- 4. Build the RAG Chain ---
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=vectorstore.as_retriever(search_kwargs={"k": 4})
)

# --- 5. Interactive Chat Loop ---
print("\n--- Hotel Data Assistant is Ready ---")
print("Type your question and press Enter. Type 'exit' to quit.\n")

while True:
    # Get the user's input
    user_query = input("You: ")
    
    # Check if the user wants to exit
    if user_query.lower() in ['exit', 'quit', 'q']:
        print("Goodbye!")
        break
    
    # Skip empty inputs
    if not user_query.strip():
        continue

    print("Assistant is thinking...")
    
    # Get the answer from the RAG chain
    response = qa_chain.invoke({"query": user_query})
    
    # Print the result
    print(f"\nAssistant: {response['result']}\n")