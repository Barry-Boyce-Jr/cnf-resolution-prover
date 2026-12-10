# Barry Boyce Jr
# CPSC 447
# Fall 2026
# 12/5/2026
# project5
# parser.py

from clause import make_initial_clauses

#header names
KB_HEADER = "KNOWLEDGE_BASE"
QUERY_HEADER = "QUERY"

#first value on a line
FIRST = 0

# Function Name: parse
# Description: reads input file line by line, and sorts each line into knowledge base or query
# Parameters:    file_path - path to the input file
# Return Value:  dict with the starting clauses in order and where each one came from
def parse(file_path):
    kb = []
    query_literals = []
    section = None

    with open(file_path, "r") as file:
        for line in file:
            line_data = line.split()

            #skips blank lines
            if not line_data:
                continue

            #switches section header based on which section we are on 
            if line_data[FIRST] == KB_HEADER or line_data[FIRST] == QUERY_HEADER:
                section = line_data[FIRST]
            #saves each knowledge base line as literals of one clause
            elif section == KB_HEADER:
                kb.append(line_data)
            #saves the query literals
            elif section == QUERY_HEADER:
                for literal in line_data:
                    query_literals.append(literal)

    #error if there is no query
    if not query_literals:
        raise ValueError(f"no query found under {QUERY_HEADER} in {file_path}")

    #builds starting clauses
    return make_initial_clauses(kb, query_literals)