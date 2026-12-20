#refer to docs\scoring_algorithm.png\
from backend.embeddings import get_embeddings
import math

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

def calculate_pull(score):
    pull = (score - 0.30) / 0.25
    return max(0.0, min(1.0, pull))

def calculate_scores(guesses,puzzle_words):
  word_embeddings=get_embeddings(guesses+puzzle_words)
  guess_embeddings=word_embeddings[0:3]
  anchor_embeddings=word_embeddings[3:]
  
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

  guess1_bank={}
  guess2_bank={}
  guess3_bank={}

  for i in range(12):
    largest=max(guess1_scores[i],guess2_scores[i],guess3_scores[i])
    if largest==guess1_scores[i]:
      guess1_bank[puzzle_words[i]]=calculate_pull(largest)

    elif largest==guess2_scores[i]:
      guess2_bank[puzzle_words[i]]=calculate_pull(largest)

    else:
      guess3_bank[puzzle_words[i]]=calculate_pull(largest)

  return [guess1_bank,guess2_bank,guess3_bank]







