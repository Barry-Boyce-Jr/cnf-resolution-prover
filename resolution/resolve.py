# Barry Boyce Jr
# CPSC 447
# Fall 2026
# 12/5/2026
# project5
# resolve.py

from clause import negate_literal, make_clause
from metrics import RESOLUTIONS_PERFORMED

# Function Name: resolve
# Description: resolves two clauses and makes a new clause for each pair of opposite literals
# Parameters:    clause_1 - first clause
#                clause_2 - second clause
#                metrics - metrics dict
# Return Value: list of resolved clauses, or empty if nothing is resolved
def resolve(clause_1, clause_2, metrics):
    resolvents = []

    #goes through the first clauses literals in sorted order so resolvents are always in the same order
    for resolved_literal in sorted(clause_1):
        negated_literal = negate_literal(resolved_literal)

        #only resolves if the negated literal is in the second clause
        if negated_literal in clause_2:
            #adds to count of resolutions performed
            metrics[RESOLUTIONS_PERFORMED] = metrics[RESOLUTIONS_PERFORMED] + 1

            #saves every literal from the first clause except the resolved literal
            literals = []
            for current in clause_1:
                if current != resolved_literal:
                    literals.append(current)
            #saves every literal from the second clause except the negated literal
            for current in clause_2:
                if current != negated_literal:
                    literals.append(current)

            #turns the saved literals into a clause and adds it to the resolvents
            resolvents.append(make_clause(literals))

    return resolvents