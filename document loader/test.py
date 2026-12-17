from langchain_community.document_loaders import PyPDFLoader

data = PyPDFLoader("document loader/siddhant_patil_9665798175.pdf")

docs = data.load()
print(docs[0].page_content)
