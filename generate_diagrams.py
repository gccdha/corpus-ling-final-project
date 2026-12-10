import spacy
from spacy import displacy


nlp = spacy.load("en_core_web_lg")
text = "She plucks the insect from the muddy twigs."

doc = nlp(text)


displacy.serve(doc)
