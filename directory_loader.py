from langchain_community.document_loaders import DirectoryLoader,TextLoader,PyPDFLoader

loader = DirectoryLoader(
				path = "dir1",
				
				glob = "*.pdf", #glob_pattern

				loader_cls = PyPDFLoader
)
#loads from a folder containing multiple files of the same type

docs = loader.load()

# docs = loader.lazy_load()
# for document in docs:
# 	print(document.metadata)
# print(docs[100].metadata)
# print(len(docs))
print(docs[700].page_content)
print(docs[567].metadata)