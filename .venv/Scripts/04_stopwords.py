import nltk
nltk.download('stopwords')
nltk.download('punkt')
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

data="I am learning Natural Language Processing in Python"
stop_word=stopwords.words("english")
print(stop_word)
token_lowered=list(map(str.lower,word_tokenize(data)))
print(token_lowered)
print([word for word in token_lowered if word not in stop_word])
