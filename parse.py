from itertools import accumulate, islice
from multiprocessing.pool import Pool

import spacy
import nltk
from spacy import displacy
import json
import io
import time
import multiprocessing
import csv

nlp = spacy.load("en_core_web_lg", 
                 exclude=["ner", "tagger", "lemmatizer", "attribute_ruler"])

# nlp = spacy.load("en_core_web_lg")
# doc = nlp('I kicked the bucket')
# # for chunk in doc.noun_chunks:
#     # print(chunk.text, chunk.root.text, chunk.root.dep_,chunk.root.head.text)
#
#
#
# #VBN is past partiple verb
#
# for token in doc:
#     if token.dep_ == "auxpass":
#         print(token.text, token.tag_, token.dep_, token.head.text, token.head.tag_)
#     # for t in token.lefts:
#     #     print(t)
#
#


def count_passive(doc):
    numpassive=0
    for token in doc:
        if token.dep_ == "auxpass":
            numpassive+=1
            # print(token.tag_, token.head.text, token.head.tag_, token.dep_)
    return numpassive
   
def count_active(doc):
    numactive=0
    for token in doc:
        if token.dep_ == "nsubj":
            numactive+=1

    return numactive


def count_active_passive(text):
    json_obj = json.loads(text)
    abstract = json_obj["abstract"]
    # print(json.dumps(json.loads(text),indent=4))
    # print(json_obj["versions"], type(json_obj["versions"]))
    doc = nlp(abstract)
    return {
        "id": json_obj["id"],
        "journal":json_obj["journal-ref"],
        "categories": json_obj["categories"], 
        "date": json_obj["versions"][0]["created"],
        "passives": count_passive(doc), 
        "actives": count_active(doc)
    }



def test_active_passive():
    f = open("passive_tests.txt");
    for line in f:
        print(count_passive(line),count_active(line), line)
    _ = f.seek(0)
    doc = nlp(f.read())
    displacy.serve(doc)


if __name__ == '__main__': 
    start = time.perf_counter_ns()
    file = open("arxiv-metadata-oai-snapshot.json")
    output = open("out.csv", "w", newline='')
    csv_fields = ["id", "journal", "categories", "date", "passives", "actives"]
    csv_writer = csv.DictWriter(output, csv_fields)
    csv_writer.writeheader()

    count = None
    if count:
        sliced_file = islice(file,count)
    else:
        sliced_file = file
        count = sum(1 for _ in file)
        file.seek(0)
    pool = Pool(16)

    

    total_sum = pool.imap_unordered(count_active_passive,sliced_file, count//20)
    active_count,passive_count = (0,0)
    for i in total_sum:
        active_count+=i["actives"]
        passive_count+=i["passives"]
        csv_writer.writerow(i)
    print(f"Found {passive_count} passives and {active_count} actives in {count} abstracts")
    end = time.perf_counter_ns()
    print(f"Completed in {(end-start)/1_000_000_000}s")

    file.close()
    output.close()
    
