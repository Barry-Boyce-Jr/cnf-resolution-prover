# Barry Boyce Jr
# CPSC 447
# Fall 2026
# 12/5/2026
# project5
# main.py

import sys

REQUIRED_ARGS = 5

# Function Name: main
# Description: 
# Parameters:
# Return Value: 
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

#only runs when main.py is run directly, not when imported
if __name__ == "__main__":
    main()