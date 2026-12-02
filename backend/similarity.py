from backend.embeddings import get_embeddings
import numpy as np

word="water"
anchors=["ice","lava","shoe"]
embeddings=get_embeddings([word]+anchors)
word_response=embeddings[0]
anchors_response1=embeddings[1]
anchors_response2=embeddings[2]
anchors_response3=embeddings[3]
def cosine_similarity(word,anchor):
    total=0
    for i,j in set(word,anchor):
        total+=abs(i)*abs(j)