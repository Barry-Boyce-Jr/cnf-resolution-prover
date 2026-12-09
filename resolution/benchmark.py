# Barry Boyce Jr
# CPSC 447
# Fall 2026
# 12/9/2026
# project5
# benchmark.py

import csv
import subprocess
import sys
import time

#the max seconds one run can take, can be changed, higher time limit increases time for benchmark.py to finish running
TIME_LIMIT = 10

# Function Name: run_test
# Description:   runs one resolution algorithm on a test file, stopping it once it
#                runs longer than TIME_LIMIT seconds
# Parameters:    algorithm - "resolution-naive" or "resolution-pruned"
#                test_file - test file name
# Return Value:  algorithm, clauses generated, resolutions performed, max queue size,
#                solve status, seconds, or "limit" for each if the search was stopped
def run_test(algorithm, test_file):
    start = time.perf_counter()

    #if stopped early from time then return limit
    try:
        run = subprocess.run([sys.executable, "main.py", algorithm, f"testing/{test_file}",
                              "last_output.txt", "last_result.csv"],
                             capture_output=True, text=True, timeout=TIME_LIMIT)
    except subprocess.TimeoutExpired:
        return algorithm, "limit", "limit", "limit", "limit", "limit"

    seconds = round(time.perf_counter() - start, 4)

    #if the solver crashed there is no result file
    if run.returncode != 0:
        return algorithm, "failed", "failed", "failed", "failed", seconds

    #reads the metrics main.py wrote to the result file
    with open("last_result.csv", "r") as file:
        metrics = file.read().strip().split(",")
    return metrics[0], metrics[1], metrics[2], metrics[3], metrics[4], seconds

# Function Name: main
# Description:   runs every test file with both algorithms and writes the summary
#                and results csv files
# Parameters:    none
# Return Value:  none
def main():
    # all combinations of test files
    # (family, file count)
    conditions = [("chain", 4), ("random", 4), ("pigeonhole", 4)]
    algorithms = ["resolution-naive", "resolution-pruned"]

    # loops through all test files & outputs results
    with open("benchmark_summary.csv", "w", newline="") as summary_file, \
         open("benchmark_results.csv", "w", newline="") as results_file:
        #summary file uses the exact header from the assignment
        summary = csv.writer(summary_file, lineterminator="\n")
        summary.writerow(["algorithm", "clauses_generated", "resolutions_performed", "max_queue_size", "solve_status"])
        #results file adds which test file and family each row is for
        results = csv.writer(results_file, lineterminator="\n")
        results.writerow(["algorithm", "clauses_generated", "resolutions_performed", "max_queue_size", "solve_status",
                          "test_file", "family", "time_seconds"])

        for family, count in conditions:
            for test_number in range(1, count + 1):
                test_file = f"{family}_{test_number}.txt"
                for algorithm in algorithms:
                    agent, generated, resolutions, max_queue, status, seconds = run_test(algorithm, test_file)
                    #only finished runs write a result file, so only they go in the summary
                    if status != "limit" and status != "failed":
                        summary.writerow([agent, generated, resolutions, max_queue, status])
                    results.writerow([agent, generated, resolutions, max_queue, status,
                                      test_file, family, seconds])
                    print(f"{algorithm} search for {test_file} complete")     # progress

#only runs when benchmark.py is run directly, not when imported
if __name__ == "__main__":
    main()