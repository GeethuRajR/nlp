# import required libraries

from sklearn.feature_extraction.text import CountVectorizer
import pandas as pd

# sample sentences
documents=[
    "I love machine learning",
    "Machine learning is fun",
    "I love Python Programming"]

# create CountVectorizer object
vectorizer=CountVectorizer()

# fit and transform the documents
X= vectorizer.fit_transform(documents)

# convert to DataFrame for better understanding
bow_df=pd.DataFrame(X.toarray(),columns=vectorizer.get_feature_names_out())

print("Vocabulary:",vectorizer.get_feature_names_out())
print("\nBag of words Matrix:\n")
print(bow_df)