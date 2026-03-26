import nltk
from nltk.stem import WordNetLemmatizer

nltk.download('wordnet')
lemmatizer=WordNetLemmatizer()
print(lemmatizer.lemmatize("plays",'v'))
print(lemmatizer.lemmatize("played",'v'))
print(lemmatizer.lemmatize("playing",'v'))
print(lemmatizer.lemmatize("play",'v'))
print(lemmatizer.lemmatize("communication",'v'))
print(lemmatizer.lemmatize("running",'v'))
print(lemmatizer.lemmatize("cats",'n'))
print(lemmatizer.lemmatize("better",'a'))