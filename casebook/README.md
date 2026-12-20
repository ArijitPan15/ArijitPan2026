# SQL casebook

Practise 576 SQL questions across 24 small, fictional databases. Run everything offline with Python 3.11 or newer and SQLite 3.28 or newer. The Python standard library supplies the database driver. Run the commands below from the repository root.

## Try one question

```console
python casebook/lab.py list
python casebook/lab.py list 01
python casebook/lab.py show 01/03
```

The last command shows a support desk dataset. Find tickets answered within five minutes. Work out the delay from the arrival and first reply times. A ticket without a reply has no observed delay.

Save your query in `my_answer.sql` and try it on both sets of records.

```console
python casebook/lab.py solve 01/03 my_answer.sql
python casebook/lab.py answer 01/03
```

<details>
<summary>Walk through the first response calculation</summary>

```sql
SELECT id
FROM tickets
WHERE reply - opened <= 5;
```

Ticket 6 arrived at minute 24 and received a reply at minute 26. The difference is two minutes. A missing reply gives a null comparison, so the row drops out of the result. Using the finish time instead would measure how long the resolution took.

</details>

## How scoring works

- Submit one read-only SQLite query. Use `-` in place of a filename to pipe SQL through standard input.
- The runner starts with `sample.sql` and repeats the query on a fresh database with `extra.sql` added. The second set can change totals, rankings and missing matches.
- Match the displayed columns by position. Aliases can differ. Duplicate rows matter. When the prompt requires an order, include an explicit `ORDER BY`.
- Each numbered SQL file includes the prompt, result columns, two expected results and a reference query. These are AI-assisted learning examples. Expected rows were captured from the reference queries. Passing two fixtures is evidence for those examples, not a proof for all inputs.
- Use local practice SQL that you trust. The runner limits result size and query steps. It is intended for local use.

## Pick a chapter

Each chapter contains 24 questions. Try `01/01` for filtering, `02/14` for a self join, `04/19` for a median, `14/18` for recursion and `24/15` for a historical join.

| No. | Dataset | Final challenge |
| --- | --- | --- |
| 01 | [Support desk queues](01_support/) | Find each assigned agent's most recent ticket with ID as tie breaker |
| 02 | [Shopping baskets](02_shop/) | Report each paid line's percentage of its basket to one decimal |
| 03 | [Library circulation](03_library/) | Count new loans in each occupied seven-day week starting on day 1 |
| 04 | [HTTP request logs](04_http/) | Show request counts in the inclusive trailing ten seconds at each arrival |
| 05 | [Course assessments](05_courses/) | Rank participants by the sum of their topic bests, without gaps |
| 06 | [Warehouse inventory](06_stock/) | Identify items responsible for at least 25 percent of dispatched units |
| 07 | [Transit smart cards](07_transit/) | Find peak simultaneous journeys using the boarding times as candidates |
| 08 | [Parcel tracking](08_shipments/) | Calculate the first hour when at least two deliveries were complete |
| 09 | [Hotel bookings](09_stays/) | Generate a count of occupied rooms for each night from 1 to 10 in order |
| 10 | [Music playback](10_music/) | Compute the share of all listening seconds for each played artist to one decimal |
| 11 | [Software deployments](11_releases/) | Show all services tied for the most production failures |
| 12 | [Recruitment pipeline](12_recruiting/) | Show the fastest hire by days from application to acceptance with ties |
| 13 | [Directory cleanup](13_text/) | Find case-insensitive names containing Jay anywhere |
| 14 | [Reporting structure](14_org/) | Identify managers whose immediate reports together earn more than the manager |
| 15 | [Football results](15_league/) | Return all match IDs with more goals than the season average |
| 16 | [Weather stations](16_sensors/) | Find the last valid temperature per site |
| 17 | [Recipe planning](17_recipes/) | Identify recipes with no milk and no beans |
| 18 | [Cinema seating](18_seats/) | Return free positions common to rows A and B |
| 19 | [Monthly subscriptions](19_plans/) | Compute the share of open subscriptions on the plus tier to one decimal as a percentage |
| 20 | [Product experiments](20_experiment/) | Calculate each variant's share of total purchase revenue to one decimal as a percentage |
| 21 | [Issue labels](21_issues/) | Identify labels used on more than one component |
| 22 | [Quality control](22_factory/) | Find the batch with the most accepted units, lowest ID breaking ties |
| 23 | [Background workers](23_jobs/) | Find the highest queue depth immediately after all enqueues and starts at any single second |
| 24 | [Historical pricing](24_history/) | Expand X into a daily price list for days 1 to 10 in order |

## Verify changes

```console
python casebook/lab.py check 04
python casebook/lab.py check
python -B -m unittest casebook.test_lab casebook.test_examples
```

The first command checks a single chapter. The second runs all 1,152 fixture comparisons. The last checks the runner and one independent calculation per chapter. The repository's `python check_labs.py` command includes this suite alongside the other labs.
