"""
@author StellaVerkijk
This script gathers pre-training data for the creation of the domain-specific medical language models.
It loads csv's, adapts the row that contains the note by anonymizing it and dividing it in chunks and then exports it to a .txt file.
This script contains a function for each hospital & year.
"""

import pandas as pd
import re
import glob
import time
import spacy
import numpy as np

#nlp = spacy.load('nl_core_news_lg')


def process_file(path):
    """
    Reads one file from the Globalise transcriptions v2
    filters out metadata
    joins short lines and breaks on whitelines (i.e., gathers text data per paragraph in a line)
    halves lines that are longer than 512 tokens split on whitespaces
    :param path: path to globalise transcription
    :return: list of lines that can be written to a new .txt file that can serve as a LineByLineDataset for transformer pre-training
    """

    # read txtfile
    with open(path, 'r') as txtfile:
        datalines = txtfile.readlines()

    # skip metadata
    lines = []
    for line in datalines:
        if line.startswith('#'):
            continue
        else:
            lines.append(line)

    # filter out double whitelines
    filter1 = []
    for i in range(0, len(lines)):
        if lines[i] != '\n':
            filter1.append(lines[i])
        try:
            if lines[i] == '\n' and lines[i+1] != '\n':
                filter1.append(lines[i])
            if lines[i] == '\n' and lines[i+1] == '\n':
                continue
        except IndexError:
            filter1.append(lines[i])

    # get indices of whitelines
    i = 0
    indices = []
    indices.append(0)
    for item in filter1:
        i += 1
        if item == '\n':
            indices.append(i)

    # create seperate lists for paragraphs
    chunks = []
    for i in range(0, len(indices)):
        try:
            temp = filter1[indices[i]:indices[i + 1]]
            chunks.append(temp)
        except IndexError:
            continue

    # delete newline encoding after each line belonging to the same paragraph
    no_newlines = []
    for l in chunks:
        temp = []
        for item in l:
            temp.append(item[:-1])
        no_newlines.append(temp)

    # join lines that are in the same paragraph to one line
    filter2 = []
    for item in no_newlines:
        filter2.append(' '.join(item))

    return(filter2)


compl_fun = process_file("transcriptions_v2/16687")

### doubting whether to split lines now or later, for now rude split in the middle for sequences longer than 512 when split on whitespaces
# with open('test5.txt', 'w') as outfile:
#     for line in compl_fun:
#         if len(line.split(' ')) > 512:
#             outfile.write(line[:int((0.5*len(line)))])
#             outfile.write('\n')
#             outfile.write(line[int((0.5*len(line))):])
#             outfile.write('\n')
#         else:
#             outfile.write(line)
#             outfile.write('\n')



def process_data():
    # Loop through directory and get all files with filenames ending in a number
    for path in glob.glob("transcriptions_v2/*"):
        print(path)
        lines = process_file(path)
        with open('data/linebyline_transcr_v2.txt', 'a', encoding='utf-8') as outfile:
            for line in lines: # 1 line is in principe 1 pagina (geen regio's in deze versie)
                if len(line.split(' ')) > 512:
                    outfile.write(line[:int((0.5 * len(line)))])
                    outfile.write('\n')
                    outfile.write(line[int((0.5 * len(line))):])
                    outfile.write('\n')
                else:
                    outfile.write(line)
                    outfile.write('\n')


process_data()




