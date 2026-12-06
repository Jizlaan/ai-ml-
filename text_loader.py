from langchain_community.document_loaders import TextLoader, PyPDFLoader
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

loader = TextLoader("poem.txt")
#loader = PyPDFLoader("LatestResume.pdf")
# loader = PyPDFLoader("DLbyOrielly.pdf")

docs = loader.load()

# for document in docs:
#     print(document.metadata)

count_vectorizer = CountVectorizer()
sparse_matrix = count_vectorizer.fit_transform(docs)

print(cosine_similarity(sparse_matrix))
#print(len(docs))
#print(docs[100].metadata)
#print(docs[100].page_content)
#print(type(docs))