# C++17 projects for data structures and operating systems

Open a terminal in `mini_projects/cpp`. Compile a project by name, for example `g++ -std=c++17 -O2 -Wall -Wextra -pedantic shuttle.cpp -o shuttle`. Run the executable with no arguments for its demo or supply your own data. On Windows use `shuttle.exe` in place of `./shuttle`.

| Try it | Algorithm | Expected result |
| --- | --- | --- |
| [Median](median.hpp) · `./median 4 1 8 6` | Two heaps, O(log n) per reading | 4.0, 2.5, 4.0, 5.0 |
| [Shuttle](shuttle.hpp) · `./shuttle 3 0 2 0,2,1 0,1,0 1,2,0` | 0–1 BFS, O(V + E) | Free route from 0 through 1 to 2 |
| [Workshops](workshops.hpp) · `./workshops 0,5,7 1,3,3 3,5,5` | Weighted interval scheduling, O(n log n) | Pick the last two for 8 points |
| [Mentors](mentors.hpp) · `./mentors 2 2 0,0 0,1 1,0` | Bipartite matching, O(VE + V) | Applicant 0 takes mentor 1 so applicant 1 can take mentor 0 |
| [Study log](study.hpp) · `./study 7 set:1,40 set:3,35 sum:1,3` | Fenwick tree, O(log n) per operation | 75 minutes |
| [Banker](banker.hpp) · `./banker 1 1:3 1:2` | Safety test for P processes and R resources, O(P²R + R) | P1 can finish first and release a unit so P0 can finish |

## Input details

- A shuttle route starts with the number of stops, origin and destination. Edges are directed triples of start, end and fare (zero or one). Use zero-based IDs.
- Workshops use start, end and points. One session can begin when the previous one ends. Ties keep the earlier result.
- Mentor input begins with the number of applicants and mentors, then each permitted applicant,mentor pair. IDs start at zero. The objective is maximum cardinality. Preference order has no weight.
- The study log takes the number of days, then one-based commands. A set replaces a day's minutes. A sum includes both endpoints.
- For Banker, specify the available vector first, then one allocated:maximum pair per process. Separate resource counts with commas. For example `./banker 0,0 1,0:1,1 0,1:1,1` cannot guarantee completion given the declared maximum demands. Unsafe does not imply an existing deadlock.

## Check your changes

Each executable has a corresponding [test program](checks). For example, compile `g++ -std=c++17 -O2 checks/workshops_test.cpp -o check_workshops` then run `./check_workshops`. Keep assertions enabled. The tests compare solutions against independently sorted data, shortest paths, exhaustive subsets, small matching graphs, direct sums and permutations of process order.
