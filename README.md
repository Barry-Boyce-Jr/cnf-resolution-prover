Barry Boyce Jr\
CPSC 447\
Fall 2026\
Project 5\
12/9/2026\
purpose: gives instructions how to run code, gives credit, and explains designs choices and results

## REQUIREMENTS
Python 3

## HOW TO RUN
1. navigate to resolution directory `resolution`
2. enter CLA `python main.py <resolution-naive|resolution-pruned> <input_file> <output_file> <result_file>`
    - (all 4 args are required)
    - (this can be recreated with any file from testing dir, for example `python main.py resolution-pruned testing/sample.txt output.txt result.csv`)
    - (output_file shows every starting clause and every resolved clause with the line numbers it was resolved from, then the STATUS line)
    - (the metrics row algorithm,clauses_generated,resolutions_performed,max_queue_size,solve_status is written to result_file)
    - (on Linux/Mac use `python3`)
3. enter CLA `python benchmark.py`
    - (benchmark_summary.csv and benchmark_results.csv will be recreated each run, located in resolution dir)
    - (this runs resolution-naive and resolution-pruned against all 12 test files in testing)
    - (main.py is run as a subprocess and the result file it writes is read and written to benchmark_summary.csv, which starts with the header from the assignment, and to benchmark_results.csv along with the test file, family, and time in seconds)
    - (any run that takes longer than TIME_LIMIT = 10 seconds is stopped and recorded as limit in benchmark_results.csv, and since it never writes a result file it is left out of benchmark_summary.csv. TIME_LIMIT can be changed in benchmark.py. This will result in longer times)

## CREDIT
Chapter 7 Lecture notes used as guide for the entailment and refutation (clause.py), the resolution rule (resolve.py), and PL-Resolution (naive.py)

Logic Supplement lecture notes used as guide for resolution algorithm steps (clause.py, naive.py)

Chapter 3 and Chapter 4 lecture notes used as guide for priority queue (pruned.py)

sample.txt in testing is the example input file from the assignment (testing/sample.txt)

Past projects used as starting structure for main.py, parser.py, metrics.py and benchmark.py

Claude AI assisted with reviewing code against the assignment, rubric, and lecture notes, drafting design options for pruned.py, resolve.py and with README table layouts/ theoretical concepts as well as assistance with wording of comments and readme file.

Claude AI assisted in drafting the pruned.py

Claude AI fully wrote the benchmark test files found in `resolution\testing` (chain, random, and pigeonhole 1-4).

## RESOLUTION MECHANICS & HEURISTIC DESIGN
Formally the prover checks if KB ⊨ Q, which means "is the query always true whenever everything in the knowledge base is true", and it does this by contradiction. The Chapter 7 lecture notes say KB ⊨ α if and only if KB ∧ ¬α is unsatisfiable, so the query is flipped (negated), added to the knowledge base, and the prover tries to show the two can't both be true. Each knowledge base line is a clause, which is a list of literals where at least one has to be true (A ~B C means A or not B or C), so the whole knowledge base is already in CNF (a list of clauses that all have to be true). The query line is read the same way, so by de morgan the opposite of "A or B" is "not A and not B", which means every query literal becomes its own one literal clause (query A becomes ~A) marked NEGATED_QUERY. If the prover ends up with the empty clause (a clause with nothing left in it, which can never be true) the knowledge base and the flipped query contradict each other, so the query is PROVED, and if it runs out of new clauses without getting there the query is NOT_PROVED. Every clause is a frozenset, since order doesn't matter and a repeated literal only counts once, and it can be a dict key so repeats and line numbers are looked up right away.

Both searches use the resolution rule from the Chapter 7 Resolution slide. The idea is that if one clause has A and another has ~A, A can't be both true and false, so whatever else is in the two clauses has to be true, and those leftover literals become a new clause. So A B and ~A C resolve to B C, and two clauses with more than one opposite pair (A ~B and ~A B) give one new clause for each pair. resolutions_performed counts every time the rule is used even if the new clause is a repeat, clauses_generated counts every new clause added to the output including the empty clause, and max_queue_size counts the most clauses being held at once, which is the whole trace for naive since it never throws a clause away, and the priority queue for pruned.

To keep the output exactly the same every run, the literals in a clause are sorted by ASCII order (A C ~B, so negated literals always end up last) and clauses are sorted shortest first and then alphabetically, for the starting clauses, each pass of naive, and pruned's priority queue. The assignment example uses both "A C ~B" (ASCII order) and "~B C" (variable name order), so ASCII order was used since it's the one the Canonical Literal Ordering rule lists. The not proved example also lists A B before ~A, but the Canonical Clause Ordering rule says shorter clauses go first, so the rule was followed.

resolution-naive follows the Chapter 7 PL-Resolution slide. Every pass resolves every pair of clauses it has and adds the new ones to the end once the pass is done, stopping as PROVED when the empty clause shows up or NOT_PROVED when a whole pass finds nothing new (the "new ⊆ clauses" check on the slide). Naive keeps every new clause, even tautologies (clauses like A ~A that are always true no matter what, so they can never help find a contradiction), since the assignment describes it as generating all possible resolvents without any pruning.

resolution-pruned uses the two heuristics from the assignment. Unit preference ("prioritizes unit clauses and short clauses first") puts the starting clauses into a priority queue (heapq) that always hands back the shortest clause next, which is resolved with every clause already taken off. Unit clauses (just one literal) go first because resolving with one always makes a shorter clause (A B ~C with ~A gives B ~C), so every step gets closer to the empty clause. Subsumption deletion ("removing clauses that are supersets of newly derived clauses") means any clause that has all of a new clause's literals plus more gets thrown out, since A B ~C can't help with anything A can't. A heap can't remove from the middle, so thrown out clauses go in a removed set and are skipped when they come off the queue, and tautologies and repeats are skipped too. For example, on sample.txt pruned resolves ~A with A B ~C to get B ~C first and finishes with resolution-pruned,5,16,5,NOT_PROVED, while naive makes tautologies like A C ~C and finishes with resolution-naive,19,585,24,NOT_PROVED.

## THEOREM PROVING PERFORMANCE ANALYSIS
The 12 test files cover 3 types of knowledge bases at 4 sizes (1-4), where chain is a line of if-then rules (p1 is true, if p1 then p2, if p2 then p3, and so on, written as ~p1 p2) with the last one as the query, random is random 3 literal clauses over x1 to xn with a random query, and pigeonhole tries to fit n+1 pigeons into n holes with no 2 pigeons sharing a hole. Every chain file is PROVED, random_1 and random_3 are PROVED and random_2 and random_4 are NOT_PROVED (checked with a truth table when they were made), and every pigeonhole file is PROVED since the pigeons can't fit, so the knowledge base contradicts itself. These results are from one run of benchmark.py with TIME_LIMIT = 10 seconds.

Table 1. Test Files

| File         | Variables | KB Clauses | Starting Clauses | Expected   |
|--------------|-----------|------------|------------------|------------|
| chain_1      | 5         | 5          | 6                | PROVED     |
| chain_2      | 10        | 10         | 11               | PROVED     |
| chain_3      | 20        | 20         | 21               | PROVED     |
| chain_4      | 40        | 40         | 41               | PROVED     |
| random_1     | 5         | 12         | 13               | PROVED     |
| random_2     | 8         | 24         | 22               | NOT_PROVED |
| random_3     | 11        | 40         | 41               | PROVED     |
| random_4     | 14        | 60         | 61               | NOT_PROVED |
| pigeonhole_1 | 2         | 3          | 4                | PROVED     |
| pigeonhole_2 | 6         | 9          | 10               | PROVED     |
| pigeonhole_3 | 12        | 22         | 23               | PROVED     |
| pigeonhole_4 | 20        | 45         | 46               | PROVED     |

Table 2. Clauses Generated — Naive vs. Pruned

| File         | Naive  | Pruned |
|--------------|--------|--------|
| chain_1      | 13     | 6      |
| chain_2      | 50     | 11     |
| chain_3      | 196    | 76     |
| chain_4      | 776    | 506    |
| random_1     | 672    | 30     |
| random_2     | limit  | 76     |
| random_3     | limit  | 1,146  |
| random_4     | limit  | limit  |
| pigeonhole_1 | 1      | 1      |
| pigeonhole_2 | 69     | 13     |
| pigeonhole_3 | limit  | 2,721  |
| pigeonhole_4 | limit  | limit  |

Table 3. Resolutions Performed — Naive vs. Pruned

| File         | Naive  | Pruned |
|--------------|--------|--------|
| chain_1      | 46     | 6      |
| chain_2      | 317    | 11     |
| chain_3      | 2,341  | 196    |
| chain_4      | 17,949 | 4,566  |
| random_1     | 3,527  | 54     |
| random_2     | limit  | 91     |
| random_3     | limit  | 3,943  |
| random_4     | limit  | limit  |
| pigeonhole_1 | 1      | 1      |
| pigeonhole_2 | 629    | 19     |
| pigeonhole_3 | limit  | 15,378 |
| pigeonhole_4 | limit  | limit  |

Table 4. Max Queue Size — Naive vs. Pruned

| File         | Naive  | Pruned |
|--------------|--------|--------|
| chain_1      | 19     | 6      |
| chain_2      | 61     | 11     |
| chain_3      | 217    | 21     |
| chain_4      | 817    | 41     |
| random_1     | 685    | 13     |
| random_2     | limit  | 26     |
| random_3     | limit  | 332    |
| random_4     | limit  | limit  |
| pigeonhole_1 | 5      | 4      |
| pigeonhole_2 | 79     | 10     |
| pigeonhole_3 | limit  | 958    |
| pigeonhole_4 | limit  | limit  |

Table 5. Solve Status

| File         | Naive  | Pruned     |
|--------------|--------|------------|
| chain_1      | PROVED | PROVED     |
| chain_2      | PROVED | PROVED     |
| chain_3      | PROVED | PROVED     |
| chain_4      | PROVED | PROVED     |
| random_1     | PROVED | PROVED     |
| random_2     | limit  | NOT_PROVED |
| random_3     | limit  | PROVED     |
| random_4     | limit  | limit      |
| pigeonhole_1 | PROVED | PROVED     |
| pigeonhole_2 | PROVED | PROVED     |
| pigeonhole_3 | limit  | PROVED     |
| pigeonhole_4 | limit  | limit      |

Table 6. Totals — Runs Where Both Searches Finished

| Group      | Runs | Naive Resolutions | Pruned Resolutions | Fewer | Naive Generated | Pruned Generated |
|------------|------|-------------------|--------------------|-------|-----------------|------------------|
| chain      | 4    | 20,653            | 4,779              | 76.9% | 1,035           | 599              |
| random     | 1    | 3,527             | 54                 | 98.5% | 672             | 30               |
| pigeonhole | 2    | 630               | 20                 | 96.8% | 70              | 14               |
| all        | 7    | 24,810            | 4,853              | 80.4% | 1,777           | 643              |

From Tables 2, 3, and 5 we can see that both searches always give the same answer, all 7 runs where both finished agree, and every status matches the expected answer in Table 1. Pruned finished 3 runs naive couldn't in 10 seconds (random_2, random_3, and pigeonhole_3), and neither finished random_4 or pigeonhole_4. Table 6 shows that across the 7 runs where both finished, naive did 24,810 resolutions and pruned only 4,853 (about 80.4% fewer), and naive generated 1,777 clauses while pruned generated 643 (about 63.8% fewer).

Tables 2 and 3 also show that pruned only helps when there's something to prune. pigeonhole_1 takes 1 resolution for both searches, since ~p1h1 resolves with p1h1 right away, so pruned has nothing to save there. The more short clauses there are the bigger the difference. random_1 is PROVED but naive needs 3,527 resolutions while pruned finds it in 54, and pigeonhole_2 takes naive 629 resolutions while pruned only needs 19. chain only gets 76.9% fewer, chain_1 and chain_2 only make unit clauses (each new unit like p2 is picked next and moves down the chain), but chain_3 and chain_4 also make 55 and 465 two literal clauses like ~p3 p5, which come from two links of the chain being resolved together whenever no unit clause is waiting. The clauses are sorted by ASCII so p10 comes before p2, which means the links don't come off the queue in chain order.

Naive held 817 clauses at once on chain_4 while pruned never had more than 41 waiting, which is the other big reason for the gap. Naive never throws a clause away and every pass tries every pair again, including pairs it already tried in earlier passes, so a pass with c clauses tries c(c - 1)/2 pairs. On sample.txt naive's 4 passes tried 10, 66, 253, and 276 pairs, and the last two passes did 518 of its 585 resolutions but only found 1 new clause. 12 of the 19 clauses naive made on sample.txt were tautologies, which can never help find the empty clause but still get paired with every clause in every pass after, while pruned skips them and only resolves each new clause with the clauses already taken off, so it finished sample.txt in 16 resolutions.

Table 5 shows that more variables make the searches give out, naive hits the limit on random_2 with only 8 variables and pigeonhole_3 with 12, and pruned makes it through random_3 (11 variables) and pigeonhole_3 (12 variables) but not random_4 (14) or pigeonhole_4 (20). The hardest runs aren't the biggest ones though, chain_4 has 40 variables and both searches finish it in under 0.3 seconds, while pigeonhole_4 only has 20 and neither does. Most runs take about 0.05 seconds, which is mostly the time it takes Python to start main.py, and the slowest runs that finished were naive on chain_4 (0.27 seconds) and pruned on pigeonhole_3 (0.32 seconds).


## THEORETICAL VS. EMPIRICAL COMPLEXITY
The Chapter 7 lecture notes say checking entailment with a truth table is O(2^n) for n symbols (every true/false combination of the variables) and that the problem is co-NP-complete, so no known algorithm can do it fast for every knowledge base. The Logic Supplement lecture notes say resolution runs in exponential time, meaning the work can double every time a variable is added. Each variable can be left out of a clause, positive, or negated, so there are at most 3^n clauses without tautologies, a NOT_PROVED run has to make every clause it can, and a naive pass over 3^n clauses tries about 9^n pairs.

Table 7. Worst Case vs. Clauses Generated

| Run          | n  | 3^n          | Naive Generated | Pruned Generated |
|--------------|----|--------------|-----------------|------------------|
| chain_4      | 40 | 1.22 x 10^19 | 776             | 506              |
| random_1     | 5  | 243          | 672             | 30               |
| random_3     | 11 | 177,147      | limit           | 1,146            |
| pigeonhole_2 | 6  | 729          | 69              | 13               |
| pigeonhole_3 | 12 | 531,441      | limit           | 2,721            |

Neither search is anywhere near the 3^n worst case on the PROVED runs, since resolution stops as soon as the empty clause is found, so it never has to make every clause. It still grows exponentially though, which is why naive hit the 10 second limit 5 times, and pigeonhole shows it the most, pruned goes from 1 resolution with 2 pigeons, to 19 with 3, to 15,378 with 4, to the limit with 5. Pruned cuts this down a lot more than naive, across the 7 runs both finished it did 4,853 resolutions compared to naive's 24,810, but it still couldn't finish random_4 or pigeonhole_4, so unit preference and subsumption make the search a lot faster without changing the exponential worst case.

chain is the one easy case, since it's only simple if-then rules, which the Chapter 7 slides say forward chaining proves in linear time. Tables 2 and 3 match this, naive's resolutions on chain grow from 46 to 317 to 2,341 to 17,949 as n doubles from 5 to 40, about 7 times more each time, which is close to n^3 and not exponential, though still more than linear since every pass resolves every pair again.

For subsumption, every new clause is checked against every other clause to see if one has all of the other's literals, so with c clauses there are at most about c^2/2 subset checks. On pigeonhole_3 pruned did 2,030,046 checks for 2,721 generated clauses (about 746 per clause) out of a most of about 3,760,000, so it does more subset checks than resolutions, but they're quick checks on small sets and they keep the queue small enough to finish runs naive can't.