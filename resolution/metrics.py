# Barry Boyce Jr
# CPSC 447
# Fall 2026
# 12/6/2026
# project5
# metrics.py

#solve statuses
PROVED = "PROVED"
NOT_PROVED = "NOT_PROVED"

#metric names
CLAUSES_GENERATED = "clauses_generated"
RESOLUTIONS_PERFORMED = "resolutions_performed"
MAX_QUEUE_SIZE = "max_queue_size"
SOLVE_STATUS = "solve_status"
TRACE = "trace"

EMPTY_CLAUSE = 0

# Function Name: make_metrics
# Description:   makes a new metrics dict with all counts starting at 0
# Parameters:    none
# Return Value:  dict of metric name to be counted
def make_metrics():
    return {
        CLAUSES_GENERATED: 0,
        RESOLUTIONS_PERFORMED: 0,
        MAX_QUEUE_SIZE: 0,
    }

# Function Name: make_result
# Description:   sets the solve status by checking if the last clause in the trace
#                is the empty clause, and puts it together with the metrics
# Parameters:    trace - list of every clause and where it came from
#                metrics - metrics dict
# Return Value:  dict with clauses_generated, resolutions_performed, max_queue_size,
#                solve_status, and the trace
def make_result(trace, metrics):
    #if an empty clause is derived, it means the status of the query is proved
    last_clause, last_source = trace[-1]
    if len(last_clause) == EMPTY_CLAUSE:
        status = PROVED
    else:
        status = NOT_PROVED
    return {
        CLAUSES_GENERATED: metrics[CLAUSES_GENERATED],
        RESOLUTIONS_PERFORMED: metrics[RESOLUTIONS_PERFORMED],
        MAX_QUEUE_SIZE: metrics[MAX_QUEUE_SIZE],
        SOLVE_STATUS: status,
        TRACE: trace,
    }