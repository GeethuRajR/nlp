import nltk
from nltk import pos_tag
from nltk import word_tokenize
nltk.download('averaged_perceptron_tagger_eng')

text=("I am learning Natural Language Processing in Python")
tokenized_text=word_tokenize(text)
tags=pos_tag(tokenized_text)
print(tags)


