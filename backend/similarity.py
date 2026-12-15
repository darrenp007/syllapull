#refer to docs\scoring_algorithm.png
from backend.embeddings import get_embeddings
import math

guesses=['camera','flowers','ocean']
anchors=['shutter', 'daisy', 'tide', 'tripod', 'coral', 'marigold', 'aperture', 'seawater', 'exposure', 'tulip', 'poppy', 'kelp']
word_embeddings=get_embeddings(guesses+anchors)
guess_embeddings=word_embeddings[0:3]
anchor_embeddings=word_embeddings[3:]
"""
each embedding for each word gets 1536 numbers in nested list.
need to compare each word to each anchor using cosine similarity 

"""

def cossim(guess,anchor):
  dotprod=0
  length1=0
  length2=0
  for x,y in zip(guess,anchor):
    dotprod+=float(x)*float(y)
  for i in guess:
    length1+=i*i
  length1=math.sqrt(length1)

  for i in anchor:
    length2+=i*i
  length2=math.sqrt(length2)

  return(dotprod/(length1*length2))

guess1_scores=[]
guess2_scores=[]
guess3_scores=[]

#each answer gets stored in its own guesses list
for i in range(3):
  for x in range(12):
    if i==0:
      guess1_scores.append(cossim(guess_embeddings[i],anchor_embeddings[x]))
    if i==1:
      guess2_scores.append(cossim(guess_embeddings[i],anchor_embeddings[x]))
    if i==2:
      guess3_scores.append(cossim(guess_embeddings[i],anchor_embeddings[x]))

for i in range(12):
  pass

print(guess1_scores)
print(guess2_scores)
print(guess3_scores)