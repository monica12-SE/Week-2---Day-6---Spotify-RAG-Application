
from langchain_community.document_loaders import PyPDFLoader

# Step 1: Define the PDF file path
pdf_path = "spotify_web_app_architecture.pdf"

# Step 2: Create the PDF loader
loader = PyPDFLoader(pdf_path)

# Step 3: Load the PDF document
documents = loader.load()

# Step 4: Display the number of pages
print("Document loaded successfully!")
print("Total pages:", len(documents))

# Step 5: Display extracted content
for i, document in enumerate(documents):
    print("\nPage:", i + 1)
    print("Source:", document.metadata["source"])
    print("Content length:", len(document.page_content))

# Step 6: Display a sample of extracted text
print("\n----- SAMPLE DOCUMENT CONTENT -----")
print(documents[0].page_content[:1000])
