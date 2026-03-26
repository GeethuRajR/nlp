import nltk
nltk.download('punkt_tab')
from nltk import word_tokenize,sent_tokenize

sent=("Natural Language Processing is part of AI.It helps computers understand language.")

print(word_tokenize(sent))
print(sent_tokenize(sent))
