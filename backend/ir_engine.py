import os
import re
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


documents = []


# ----------------------------
# Load Wikipedia
# ----------------------------

wiki_path = "../datasets/wikipedia/wikipedia.txt"

if os.path.exists(wiki_path):

    with open(wiki_path, "r", encoding="utf-8") as file:

        text = file.read()

        for para in text.split("\n"):

            if len(para.strip()) > 20:
                documents.append(para.strip())



# ----------------------------
# Load Books
# ----------------------------

books_path = "../datasets/books/books.txt"

if os.path.exists(books_path):

    with open(books_path, "r", encoding="utf-8") as file:

        text = file.read()

        for para in text.split("\n"):

            if len(para.strip()) > 20:
                documents.append(para.strip())



# ----------------------------
# Load News
# ----------------------------

news_path = "../datasets/news/news.csv"

if os.path.exists(news_path):

    news = pd.read_csv(news_path)

    for article in news["content"]:

        documents.append(article)



# ----------------------------
# TF-IDF Model
# ----------------------------

vectorizer = TfidfVectorizer(
    stop_words="english"
)


vectors = vectorizer.fit_transform(documents)



# ----------------------------
# IR Answer
# ----------------------------

def ir_answer(question):


    question_vector = vectorizer.transform(
        [question]
    )


    similarity = cosine_similarity(
        question_vector,
        vectors
    )


    best_index = similarity.argmax()


    score = similarity[0][best_index]


    paragraph = documents[best_index]


    # Extract best sentence

    sentences = re.split(
        r'(?<=[.!?]) +',
        paragraph
    )


    answer = sentences[0]


    for sentence in sentences:

        if any(word.lower() in sentence.lower()
               for word in question.split()):

            answer = sentence
            break



    return {


        "answer": answer,


        "source":
        "Wikipedia / Books / News",


        "confidence":
        str(round(float(score)*100,2))+"%"


    }