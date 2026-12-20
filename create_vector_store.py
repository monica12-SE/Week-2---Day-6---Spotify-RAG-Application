
from dotenv import load_dotenv

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS

# 1. Load API key
load_dotenv()

# 2. Load the Spotify architecture PDF
loader = PyPDFLoader("spotify_web_app_architecture.pdf")
documents = loader.load()

print("PDF loaded successfully!")
print("Total pages:", len(documents))

# 3. Split PDF into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    length_function=len
)

chunks = text_splitter.split_documents(documents)

print("Total chunks:", len(chunks))

# 4. Initialize Gemini embedding model
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

# 5. Convert chunks into embeddings and store in FAISS
vector_store = FAISS.from_documents(chunks, embeddings)

print("FAISS vector database created successfully!")

# 6. Save the vector database locally
vector_store.save_local("spotify_faiss_index")

print("FAISS database saved successfully!")