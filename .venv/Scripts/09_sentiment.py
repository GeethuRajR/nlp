import nltk
nltk.download('vader_lexicon')
from nltk.sentiment import SentimentIntensityAnalyzer


# initialize analyzer
sia=SentimentIntensityAnalyzer()

text=input("Enter a sentence:")

score=sia.polarity_scores(text)
print("Sentiment Score:",score)

if score['compound']>=0.05:
    print("Positive Sentiment")
elif score['compound']<=0.05:
    print("Negative Sentiment")
else:
    print("Neutral sentiment")