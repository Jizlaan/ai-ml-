from langchain_community.document_loaders import TextLoader, PyPDFLoader

#loader = TextLoader("poem.txt")
#loader = PyPDFLoader("LatestResume.pdf")
loader = PyPDFLoader("DLbyOrielly.pdf")

docs = loader.lazy_load()

for document in docs:
    print(document.metadata)

#print(len(docs))
#print(docs[100].metadata)
#print(docs[100].page_content)
#print(type(docs))