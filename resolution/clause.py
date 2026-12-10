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
# Description:   negates a literal (positive to negative or negative to positive)
# Parameters:    literal - literal to negate
# Return Value:  negated literal
def negate_literal(literal):
    #if the literal is negated, return the positive literal
    if literal[FIRST] == NEGATION:
        return literal[FIRST + 1:]
    #If the literal is not negated, add the negation symbol to the front
    return NEGATION + literal

# Function Name: negate_query
# Description:   negates the literals in the query and makes each literal its own clause
# Parameters:    query_literals - list of literals from the query line
# Return Value:  list of negated query clauses
def negate_query(query_literals):
    negated = []
    for literal in query_literals:
        negated.append(make_clause([negate_literal(literal)]))
    return negated

# Function Name: make_clause
# Description:   creates a clause of literals as a frozenset
# Parameters:    literals - list of literals
# Return Value:  clause as a frozenset
def make_clause(literals):
    return frozenset(literals)

# Function Name: clause_order
# Description:   gives the order of a clause, by length (smallest to largest)
#                and then alphabetical order of the literals within the clause
# Parameters:    clause - clause to order
# Return Value:  tuple of the clause length and its sorted literals
def clause_order(clause):
    return (len(clause), tuple(sorted(clause)))

# Function Name: format_clause
# Description:   turns a clause into a line of literals sorted lexicographically
# Parameters:    clause - clause to format
# Return Value:  sorted literals as a string, or EMPTY if the clause is empty
def format_clause(clause):
    #if a clause is empty, the word "EMPTY" is returned
    if len(clause) == EMPTY_LENGTH:
        return EMPTY_CLAUSE
    return " ".join(sorted(clause))

# Function Name: sort_clauses
# Description:   sorts the clauses first by length and then lexicographically
# Parameters:    clauses - clauses to sort
# Return Value:  sorted list of clauses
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
# Description:   makes the starting clauses from the knowledge base and the
#                negated query, and saves where each clause came from
# Parameters:    kb - list of literal lists, one for each knowledge base line
#                query_literals - list of literals from the query line
# Return Value:  dict with the sorted starting clauses and where each one came from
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
# Description:   returns whether a clause came from KB or NEGATED_QUERY
# Parameters:    initial_clauses - dict of starting clauses and their origins
#                clause - clause to look up
# Return Value:  KB or NEGATED_QUERY
def get_origin(initial_clauses, clause):
    return initial_clauses[ORIGINS][clause]

# Function Name: is_tautology
# Description:   checks if a clause has a literal and its negation
# Parameters:    clause - clause to check
# Return Value:  True if the clause is a tautology, False if not
def is_tautology(clause):
    #a clause with a literal and its negation is always true
    for literal in clause:
        if negate_literal(literal) in clause:
            return True
    return False

# Function Name: is_superset
# Description:   checks if a clause has every literal in the derived clause
# Parameters:    clause - clause to check
#                derived_clause - newly resolved clause
# Return Value:  True if the clause is a superset of the derived clause, False if not
def is_superset(clause, derived_clause):
    #returns false if a literal in the derived clause isn't in the clause
    for literal in derived_clause:
        if literal not in clause:
            return False
    return True