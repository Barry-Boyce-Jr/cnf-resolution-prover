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
# Description:   adds every starting clause to the trace in sorted order with its
#                origin, and saves each clause's line number
# Parameters:    initial_clauses - dict of starting clauses and their origins
# Return Value:  trace list and dict of each clause's line number
def start_trace(initial_clauses):
    #stores each clause with its origin, and stores the line number of each clause
    trace = []
    line_numbers = {}

    #goes through the starting clauses in sorted order and adds each one to the trace
    for clause in initial_clauses[CLAUSES]:
        trace.append((clause, get_origin(initial_clauses, clause)))
        #saves the clauses line number, which is the length of the trace after adding it
        line_numbers[clause] = len(trace)

    return trace, line_numbers

# Function Name: add_resolved_clause
# Description:   adds a resolved clause and its parents to the trace, and saves
#                its line number
# Parameters:    trace - list of every clause and where it came from
#                line_numbers - dict of each clause's line number in the trace
#                resolved_clause - newly resolved clause
#                parents - line numbers of the two clauses it was resolved from
#                metrics - metrics dict
# Return Value:  none
def add_resolved_clause(trace, line_numbers, resolved_clause, parents, metrics):
    #stores resolved clause and parents into trace
    trace.append((resolved_clause, parents))
    line_numbers[resolved_clause] = len(trace)

    #adds to count of clauses generated
    metrics[CLAUSES_GENERATED] = metrics[CLAUSES_GENERATED] + 1

# Function Name: pl_resolution
# Description:   resolves every pair of clauses in the trace each pass and adds the
#                new ones, until the empty clause is found or nothing new is found
# Parameters:    trace - list of every clause and where it came from
#                line_numbers - dict of each clause's line number in the trace
#                metrics - metrics dict
# Return Value:  none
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
# Description:   plain resolution, resolves every pair of clauses each pass and
#                keeps every new clause
# Parameters:    initial_clauses - dict of starting clauses and their origins
# Return Value:  dict with clauses_generated, resolutions_performed, max_queue_size,
#                solve_status, and the trace
def naive(initial_clauses):
    #metrics reset every search
    metrics = make_metrics()
    #puts the starting clauses into trace
    trace, line_numbers = start_trace(initial_clauses)
    #resolves until the empty clause is found or nothing new is found
    pl_resolution(trace, line_numbers, metrics)
    #saves the most clauses held by trace
    metrics[MAX_QUEUE_SIZE] = len(trace)
    #builds the result from trace and metrics
    return make_result(trace, metrics)