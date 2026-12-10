import csv
import pandas as pd
from matplotlib import pyplot as plt
from datetime import datetime
from enum import Enum, StrEnum, auto
import json
import spacy
import arxiv_categories

# nlp = spacy.blank("en")
# nlp.add_pipe("sentencizer")
file = open("new_out.csv", newline='')
reader = csv.reader(file)








# TODO: for each line of the csv, get the associated json entry, get the length of the absstract, and
# add that as a field in the csv
def fix_data():
    json_file = open("arxiv-metadata-oai-snapshot.json")
    abstract_dict = {};
    for line in json_file:
        parsed_json =json.loads(line)
        abstract_dict[parsed_json["id"]] = parsed_json["abstract"]
    
    new_file = open("new_out.csv", "w", newline='') 
    writer = csv.writer(new_file)
    i = 0
    lines = 3352872
    for current in reader:
        i+=100
        print(i/lines)
        if current[0] == "id":
            current.append("words")
            current.append("sentences")
        else:
            abstract = abstract_dict[current[0]]
            processed_abstract = nlp(abstract_dict[current[0]])
            current.append(str(sum(not t.is_punct and not t.is_space for t in processed_abstract)))
            current.append(str(sum(1 for _ in processed_abstract.sents)))
        writer.writerow(current)
        # print(current)

    new_file.close()
    json_file.close()


def get_data():
    #TODO: find a good way to process the date,
    # split up the categories and subcategories in a processable way
    # return a dict with the parsed data. Somehow store a dict (list?) of categories / subcategories
    # to use.


    dictreader = csv.DictReader(file)

    out = []
    i = 0

    for line in dictreader:
        i+=100
        if (i/3600000) == (i//3600000):
            print(i//3600000, "%", end="\r")

        line["categories"] = process_categories(line["categories"])
        line["date"] = datetime.strptime(line["date"], "%a, %d %b %Y %H:%M:%S GMT")
        out.append(line)
    return out

uncategories = []

def process_categories(cat_string):
    try:
        out =[arxiv_categories.CATEGORY_LOOKUP[s] for s in cat_string.split()] 
    except KeyError:
        out=[]
        for s in cat_string.split():
            if not s in arxiv_categories.CATEGORY_LOOKUP:
                if not s in uncategories:
                    uncategories.append(s)
                    print(s) # if tis prints anything add it to the legacy categories in generate_categories.py to map to its modern version
            else:
                out.append(arxiv_categories.CATEGORY_LOOKUP[s])
    return out


    

# fix_data()

def graph_data(data):
    df = pd.DataFrame(data)
    print(df.head())

graph_data(get_data())
    

file.close()




# for line in reader:
#     categories = line[2].split()
#     print(categories)
#     for cat in categories:
        # subcategories = 

# graph difference between published and unpublished data
# double bar graph of use of active and passive over time
# graph of active and passive by field (ratio? per 1000 words?)


