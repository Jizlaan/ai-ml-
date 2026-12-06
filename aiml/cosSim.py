from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

doc_1 = "NASA launched a new telescope to explore distant galaxies and study black holes in deep space."
doc_2 = "Astronomers use space telescopes to observe distant stars, galaxies, and cosmic phenomena."
doc_3 = "Fresh pasta dough requires simple ingredients like flour, eggs, olive oil, and a pinch of salt."

documents = [doc_1, doc_2, doc_3]

count_vectorizer = CountVectorizer()
'''' convert the given document list into a word matrix, it is sparse matrix'''
sparse_doc_matrix = count_vectorizer.fit_transform(documents)

print(cosine_similarity(sparse_doc_matrix))

