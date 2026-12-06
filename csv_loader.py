from langchain_community.document_loaders import CSVLoader

loader = CSVLoader("products.csv")

docs = loader.load()

print(docs[0].metadata)
print(docs[0].page_content)
print(type(docs))
print(len(docs))