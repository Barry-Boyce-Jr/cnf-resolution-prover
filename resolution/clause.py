# Barry Boyce Jr
# CPSC 447
# Fall 2026
# 12/5/2026
# project5
# clause.py

#negation symbol at the front of a negative literal
NEGATION = "~"

#first character of a literal
FIRST = 0

#how the empty clause is written in the output and its length
EMPTY_CLAUSE = "EMPTY"
EMPTY_LENGTH = 0

#where a starting clause came from
FROM_KB = "KB"
FROM_NEGATED_QUERY = "NEGATED_QUERY"

#labels for initial clauses dict
CLAUSES = "clauses"
ORIGINS = "origins"

# Function Name: negate_literal
# Description: negates a literal (positive to negative or negative to positive)
# Parameters:
# Return Value:
def negate_literal(literal):
    #if the literal is negated, return the positive literal
    if literal[FIRST] == NEGATION:
        return literal[FIRST + 1:]
    #If the literal is not negated, add the negation symbol to the front
    return NEGATION + literal

# Function Name: negate_query
# Description: Negates the literals in the query and makes each literal its own clause
# Parameters:
# Return Value:
def negate_query(query_literals):
    negated = []
    for literal in query_literals:
        negated.append(make_clause([negate_literal(literal)]))
    return negated

# Function Name: make_clause
# Description: Creates a clause of literals as a frozenset
# Parameters:
# Return Value:
def make_clause(literals):
    return frozenset(literals)

# Function Name: clause_order
# Description: Orders sets of clauses by length (smallest to largest)
#              and alphabetical order of the literals within a clause
# Parameters:
# Return Value:
def clause_order(clause):
    return (len(clause), tuple(sorted(clause)))

# Function Name: format_clause
# Description: Sorts literals lexicographically
# Parameters:
# Return Value:
def format_clause(clause):
    #if a clause is empty, the word "EMPTY" is returned
    if len(clause) == EMPTY_LENGTH:
        return EMPTY_CLAUSE
    return " ".join(sorted(clause))

# Function Name: sort_clauses
# Description: Sorts the clauses first by length and then lexicographically
# Parameters:
# Return Value:
def sort_clauses(clauses):
    #pairs clauses with it's length and a list of the literals within a clause in alphabetical order
    #sorts this pairing by length, and then lexicographically if the same length
    ordered_pairs = []
    for clause in clauses:
        ordered_pairs.append((clause_order(clause), clause))
    ordered_pairs.sort()

    #After being sorted, the clauses are then places in an ordered list
    ordered = []
    for order, clause in ordered_pairs:
        ordered.append(clause)
    return ordered

# Function Name: make_initial_clauses
# Description: 
# Parameters:
# Return Value:
def make_initial_clauses(kb, query_literals):
    #stores where each clause originates from once each
    origins = {}

    #stores every line in knowledge base into origins as a clause
    for literals in kb:
        origins[make_clause(literals)] = FROM_KB

    #stores every clause in negated query into origins as a clause
    for clause in negate_query(query_literals):
        origins[clause] = FROM_NEGATED_QUERY

    #returns the clauses sorted by length then alphabetically, and origins
    return {
        CLAUSES: sort_clauses(origins),
        ORIGINS: origins,
    }

# Function Name: get_origin
# Description: returns whether a clause came from KB or NEGATED_QUERY
# Parameters:
# Return Value:
def get_origin(initial_clauses, clause):
    return initial_clauses[ORIGINS][clause]

# Function Name: is_tautology
# Description:
# Parameters:
# Return Value: 
def is_tautology(clause):
    #a clause with a literal and its negation is always true
    for literal in clause:
        if negate_literal(literal) in clause:
            return True
    return False

# Function Name: is_superset
# Description:
# Parameters:
# Return Value: 
def is_superset(clause, derived_clause):
    #returns false if a literal in the derived clause isn't in the clause
    for literal in derived_clause:
        if literal not in clause:
            return False
    return True