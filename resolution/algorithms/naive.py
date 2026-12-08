# Barry Boyce Jr
# CPSC 447
# Fall 2026
# 12/7/2026
# project5
# naive.py

from clause import CLAUSES, EMPTY_LENGTH, get_origin, sort_clauses
from resolve import resolve
from metrics import make_metrics, make_result, CLAUSES_GENERATED, MAX_QUEUE_SIZE

# Function Name: start_trace
# Description:
# Parameters:
# Return Value:
def start_trace(initial_clauses, metrics):
    #stores each clause with its origin, and stores the line number of each clause
    trace = []
    line_numbers = {}

    #goes through the starting clauses in sorted order and adds each one to the trace
    for clause in initial_clauses[CLAUSES]:
        trace.append((clause, get_origin(initial_clauses, clause)))
        #saves the clauses line number, which is the length of the trace after adding it
        line_numbers[clause] = len(trace)

    #sets max queue size to how many starting clauses there are
    metrics[MAX_QUEUE_SIZE] = len(trace)
    return trace, line_numbers

# Function Name: add_resolved_clause
# Description:
# Parameters:
# Return Value:  
def add_resolved_clause(trace, line_numbers, resolved_clause, parents, metrics):
    #stores resolved clause and parents into trace
    trace.append((resolved_clause, parents))
    line_numbers[resolved_clause] = len(trace)

    #adds to count of clauses generated
    metrics[CLAUSES_GENERATED] = metrics[CLAUSES_GENERATED] + 1

    #saves the most clauses held by trace
    metrics[MAX_QUEUE_SIZE] = max(metrics[MAX_QUEUE_SIZE], len(trace))

# Function Name: pl_resolution
# Description:
# Parameters:
# Return Value:
def pl_resolution(trace, line_numbers, metrics):
    while True:
        #stores the new resolved clauses found with their parents
        new = {}

        #resolves every pair of clauses in trace
        clause_count = len(trace)
        for i in range(clause_count):
            for j in range(i + 1, clause_count):
                clause_i, origin_i = trace[i]
                clause_j, origin_j = trace[j]
                #saves the line numbers of both clauses
                parents = (line_numbers[clause_i], line_numbers[clause_j])

                for resolved_clause in resolve(clause_i, clause_j, metrics):
                    #empty clause means the query is proved
                    if len(resolved_clause) == EMPTY_LENGTH:
                        add_resolved_clause(trace, line_numbers, resolved_clause, parents, metrics)
                        return
                    #only saves resolved clauses that haven't been found yet
                    if resolved_clause not in line_numbers and resolved_clause not in new:
                        new[resolved_clause] = parents

        #no new clauses means theres nothing left to resolve and no contradiction was found
        if not new:
            return
        
        #adds the new resolved clauses to trace sorted by length then lexicographically
        for resolved_clause in sort_clauses(new):
            add_resolved_clause(trace, line_numbers, resolved_clause, new[resolved_clause], metrics)

# Function Name: naive
# Description:
# Parameters:
# Return Value:
def naive(initial_clauses):
    #metrics reset every search
    metrics = make_metrics()
    #puts the starting clauses into trace
    trace, line_numbers = start_trace(initial_clauses, metrics)
    #resolves until the empty clause is found or nothing new is found
    pl_resolution(trace, line_numbers, metrics)

    #builds the result from trace and metrics
    return make_result(trace, metrics)