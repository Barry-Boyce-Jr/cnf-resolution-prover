# Barry Boyce Jr
# CPSC 447
# Fall 2026
# 12/5/2026
# project5
# main.py

import sys
from parser import parse
from metrics import CLAUSES_GENERATED, RESOLUTIONS_PERFORMED, MAX_QUEUE_SIZE, SOLVE_STATUS, TRACE
from clause import FROM_KB, FROM_NEGATED_QUERY, format_clause
from algorithms.naive import naive
from algorithms.pruned import pruned

REQUIRED_ARGS = 5

# Function Name: main
# Description:   checks the command line arguments, runs the chosen search, and
#                writes the trace and metrics to their files 
# Parameters:    none
# Return Value:  none
def main():
    #error if usage incorrect
    if len(sys.argv) < REQUIRED_ARGS:
        print("Usage: python main.py <resolution-naive|resolution-pruned> <input_file> <output_file> <result_file>", file=sys.stderr)
        sys.exit(1)

    #saves cla
    algorithm = sys.argv[1]
    input_file = sys.argv[2]
    output_file = sys.argv[3]
    result_file = sys.argv[4]

    #error for algorithm cla
    if algorithm != "resolution-naive" and algorithm != "resolution-pruned":
        print("algorithm must be 'resolution-naive' or 'resolution-pruned'", file=sys.stderr)
        sys.exit(1)

    #builds the starting clauses from the input file
    initial_clauses = parse(input_file)

    #all searches
    if algorithm == "resolution-naive":
        result = naive(initial_clauses)
    elif algorithm == "resolution-pruned":
        result = pruned(initial_clauses)

    #writes trace to output file
    with open(output_file, "w") as file:
        trace = result[TRACE]
        line_number = 0
        for clause, source in trace:
            line_number = line_number + 1
            #starting clauses show where they came from, resolved clauses show their parents
            if source == FROM_KB or source == FROM_NEGATED_QUERY:
                origin = f"({source})"
            else:
                parent_1, parent_2 = source
                origin = f"[resolve {parent_1}, {parent_2}]"
            file.write(f"{line_number}: {format_clause(clause)} {origin}\n")
        file.write(f"STATUS: {result[SOLVE_STATUS]}\n")

    #writes metrics to result file
    with open(result_file, "w") as file:
        file.write(f"{algorithm},{result[CLAUSES_GENERATED]},{result[RESOLUTIONS_PERFORMED]},"
                   f"{result[MAX_QUEUE_SIZE]},{result[SOLVE_STATUS]}\n")
    

#only runs when main.py is run directly, not when imported
if __name__ == "__main__":
    main()