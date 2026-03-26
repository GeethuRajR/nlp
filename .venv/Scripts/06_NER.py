import spacy
spacy.cli.download("en_core_web_sn")
nlp=spacy.load("en_core_web_sn")
text="Apple was founded by Steve Jobs in California in 1976."
doc=nlp(text)
for ent in doc.ents:
    print("Text:",ent.text)
    print("Label:",ent.label_)
