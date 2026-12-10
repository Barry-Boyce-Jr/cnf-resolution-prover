# Barry Boyce Jr
# CPSC 447
# Fall 2026
# 12/8/2026
# project5
# pruned.py

import heapq
from clause import EMPTY_LENGTH, sort_clauses, clause_order, is_tautology, is_superset
from resolve import resolve
from metrics import make_metrics, make_result, MAX_QUEUE_SIZE
from algorithms.naive import start_trace, add_resolved_clause

# Function Name: make_queue
# Description:   puts every starting clause that isn't a tautology into a priority
#                queue, ordered by length and then lexicographically
# Parameters:    trace - list of every clause and where it came from
# Return Value:  priority queue of starting clauses
def make_queue(trace):
    queue = []
    #goes through every starting clause
    for clause, origin in trace:
        #tautologies are always true, so they are never added
        if not is_tautology(clause):
            heapq.heappush(queue, (clause_order(clause), clause))
    return queue

# Function Name: remove_supersets
# Description:   removes every clause already resolved or still in the queue that
#                has every literal in the resolved clause
# Parameters:    resolved_clause - newly resolved clause
#                used - list of clauses already resolved
#                in_queue - set of clauses still in the queue
#                removed - set of removed clauses
# Return Value:  none
def remove_supersets(resolved_clause, used, in_queue, removed):
    #checks the clauses already resolved
    for clause in used:
        if is_superset(clause, resolved_clause):
            removed.add(clause)

    #checks the clauses still waiting in the queue
    for clause in list(in_queue):
        if is_superset(clause, resolved_clause):
            removed.add(clause)
            in_queue.discard(clause)

# Function Name: unit_preference_resolution
# Description:   takes the shortest clause off the queue and resolves it with every
#                clause already resolved, until the empty clause is found or the
#                queue is empty
# Parameters:    trace - list of every clause and where it came from
#                line_numbers - dict of each clause's line number in the trace
#                metrics - metrics dict
# Return Value:  none
def unit_preference_resolution(trace, line_numbers, metrics):
    queue = make_queue(trace)

    #keeps track of clauses waiting in the queue
    in_queue = set()
    for order, clause in queue:
        in_queue.add(clause)
    metrics[MAX_QUEUE_SIZE] = len(in_queue)

    used = []
    removed = set()

    #keeps going until there are no clauses left in the queue
    while queue:
        #takes the shortest clause off the queue
        order, given = heapq.heappop(queue)
        in_queue.discard(given)

        #skips clauses removed while waiting in the queue
        if given in removed:
            continue

        #stores the new resolved clauses found with their parents
        new = {}

        #resolves the given clause with every clause already resolved
        for clause in used:
            if clause in removed:
                continue
            #saves the line numbers of both clauses, smaller first
            line_1 = line_numbers[clause]
            line_2 = line_numbers[given]
            parents = (min(line_1, line_2), max(line_1, line_2))

            for resolved_clause in resolve(clause, given, metrics):
                #empty clause means the query is proved
                if len(resolved_clause) == EMPTY_LENGTH:
                    add_resolved_clause(trace, line_numbers, resolved_clause, parents, metrics)
                    return
                #only saves resolved clauses that arent tautologies and havent been found yet
                if is_tautology(resolved_clause):
                    continue
                if resolved_clause not in line_numbers and resolved_clause not in new:
                    new[resolved_clause] = parents

        used.append(given)

        #adds the new resolved clauses to trace sorted by length then lexicographically
        for resolved_clause in sort_clauses(new):
            add_resolved_clause(trace, line_numbers, resolved_clause, new[resolved_clause], metrics)
            #removes clauses the new resolved clause makes useless
            remove_supersets(resolved_clause, used, in_queue, removed)
            #adds the new resolved clause to the queue
            heapq.heappush(queue, (clause_order(resolved_clause), resolved_clause))
            in_queue.add(resolved_clause)

            #saves the most clauses held by the queue
            metrics[MAX_QUEUE_SIZE] = max(metrics[MAX_QUEUE_SIZE], len(in_queue))

# Function Name: pruned
# Description:   resolution with unit preference and subsumption deletion, resolves
#                the shortest clause first and removes supersets of new clauses
# Parameters:    initial_clauses - dict of starting clauses and their origins
# Return Value:  dict with clauses_generated, resolutions_performed, max_queue_size,
#                solve_status, and the trace
def pruned(initial_clauses):
    #metrics reset every search
    metrics = make_metrics()
    #puts the starting clauses into trace
    trace, line_numbers = start_trace(initial_clauses)
    #resolves until the empty clause is found or the queue is empty
    unit_preference_resolution(trace, line_numbers, metrics)
    #builds the result from trace and metrics
    return make_result(trace, metrics)