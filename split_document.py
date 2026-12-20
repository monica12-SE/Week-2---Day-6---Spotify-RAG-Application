
# Import required libraries
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# STEP 1: Load the PDF
pdf_path = "spotify_web_app_architecture.pdf"

loader = PyPDFLoader(pdf_path)

documents = loader.load()

print("PDF loaded successfully!")
print("Total pages:", len(documents))


# STEP 2: Create Text Splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    length_function=len,
    separators=["\n\n", "\n", " ", ""]
)


# STEP 3: Split the document
chunks = text_splitter.split_documents(documents)


# STEP 4: Display chunk information
print("\nDocument splitting completed!")

print("Total chunks created:", len(chunks))


# STEP 5: Display the first chunk
print("\n----- FIRST CHUNK -----")

print(chunks[0].page_content)


# STEP 6: Display chunk metadata
print("\n----- CHUNK METADATA -----")

print(chunks[0].metadata)


# STEP 7: Display chunk sizes
print("\n----- CHUNK SIZES -----")

for i, chunk in enumerate(chunks):
    print(
        f"Chunk {i + 1}: "
        f"{len(chunk.page_content)} characters"
    )
