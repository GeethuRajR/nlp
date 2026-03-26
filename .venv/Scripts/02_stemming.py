from nltk.stem import PorterStemmer

porter=PorterStemmer()
print(porter.stem("play"))
print(porter.stem("plays"))
print(porter.stem("played"))
print(porter.stem("playing"))
print(porter.stem("Communication"))