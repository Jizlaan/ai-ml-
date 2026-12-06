from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

doc1 ="""Oswald was placed in juvenile detention at age twelve for truancy, during which he was assessed by a psychiatrist as "emotionally disturbed" because of the lack of normal family life. He attended twelve schools in his youth, quitting repeatedly, and at age seventeen he joined the Marines, where he was court-martialed twice and jailed. He also became interested in Marxism from a young age. In 1959, he was discharged from active duty into the Marine Corps Reserve, then flew to Europe and defected to the Soviet Union. ."""

doc2 ="""Harry Potter is a series of seven children's fantasy novels written by British author J. K. Rowling. The novels chronicle the lives of a young wizard, Harry Potter, and his friends, Ron Weasley and Hermione Granger, among others, all of whom are students at Hogwarts School of Witchcraft and Wizardry. The main story arc concerns Harry's conflict with Lord Voldemort, a dark wizard who intends to become immortal, overthrow the wizard governing body known as the Ministry of Magic, and subjugate all wizards and non-magical people, known in-universe as Muggles."""

doc3 = """Joanne Rowling;[1] born 31 July 1965), better known by her pen name J. K. Rowling, is a British author, philanthropist, producer and screenwriter. She is best known for writing Harry Potter, a seven-volume fantasy series about a young wizard and the best-selling book series in history, with over 600 million copies sold. She also writes Cormoran Strike, an ongoing crime fiction series, under the alias Robert Galbraith."""

docs = [doc1, doc2, doc3]

count_vectorizer = CountVectorizer()
sparse_matrix = count_vectorizer.fit_transform(docs)

print(cosine_similarity(sparse_matrix))