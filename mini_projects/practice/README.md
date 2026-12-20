# Interview practice

Try a short round, explain your reasoning and then read the worked answer. The bank contains **40 concepts with 25 deterministic examples each**. The 1,000 exercises share templates with different data and calculations.

## Quick start

Inside `mini_projects`, run these commands with Python 3.11 or newer. Terminal practice uses the standard library.

```sh
python -m practice --list
python -m practice --item slicing-01
python -m practice --track networks --count 5 --seed 7
python -m practice --count 10
```

Enter a whole number, `h` for a hint, `s` to see the answer without attempting it, or `q` to finish. An invalid answer prompts you again. Repeat a round with the same seed, selection and Python version. Use the exact item ID to revisit a problem across versions. Terminal scores live only for that round.

## Pick a topic

| Track | Topics | Verification |
| --- | --- | --- |
| [python](topics/python_basics.py) | Slices, list references, grouping, iterators, closures | Run the examples with an isolated Python interpreter |
| [django](topics/django.py) | ORM filters, exclusion, slicing, REST pagination and validation | Issue real requests against the local test database |
| [sql](topics/sql.py) | Counts, grouping, pairs, ranking and running totals | Execute every reference query with SQLite |
| [dsa](topics/dsa.py) | Binary search, inversions, independent sums, windows and merging | Check against sorting and exhaustive reference algorithms |
| [java](topics/java.py) | Division, references, overload resolution, streams and heaps | Compile all source snippets with the Java check |
| [cpp](topics/cpp.py) | References, upper bounds, adjacent duplicates, stacks and maps | Build all snippets as C++17 and compare output |
| [networks](topics/networks.py) | Address blocks, host capacity, fragmentation, offsets and routes | Compare the IPv4 simulator with direct arithmetic |
| [os](topics/operating.py) | FCFS, SJF, round robin, LRU and SCAN | Cross-check scheduling, memory and disk calculations |

## Try one by hand

For `slicing-01`, the list contains the integers 0 through 8. The slice `items[1:-1:3]` starts at index 1, advances by three and stops before the last entry. The selected values are 1, 4 and 7. Their sum is **12**.

## Verify the bank

Follow [the project setup](../README.md) and run `python check.py`. This executes the Django tests and the Java and C++ builds. To check only the catalog and terminal interface without external packages, use `python -m unittest practice.checks.test_catalog practice.checks.test_cli`. The compiler checks use only repository-defined snippets. Submitted answers are parsed as integers.
