# Interview practice

Try a short round, explain your reasoning and then read the worked answer. The bank contains **40 concepts with 25 deterministic examples each**. The 1,000 exercises share templates with different data and calculations.

## Quick start in the terminal

Inside `mini_projects`, run these commands with Python 3.11 or newer. Terminal practice uses the standard library.

```sh
python -m practice --list
python -m practice --item slicing-01
python -m practice --track networks --count 5 --seed 7
python -m practice --count 10
```

Enter a whole number, `h` for a hint, `s` to see the answer without attempting it, or `q` to finish. An invalid answer prompts you again. Repeat a round with the same seed, selection and Python version. Use the exact item ID to revisit a problem across versions. Terminal scores live only for that round.

## Save progress in Django

Follow the [Windows or Linux setup](../README.md#start-on-windows). After installing an update, run `python manage.py migrate` in your activated environment before starting the server again.

1. Create a local account, sign in and open [Practice](http://127.0.0.1:8000/practice/).
2. Choose **Try the first question** or [search by concept](http://127.0.0.1:8000/practice/browse/?q=subnet). Open a hint before submitting if you need it.
3. Submit a whole number. Compare the explanation with your reasoning. **Save for later** bookmarks an exercise without affecting attempts.
4. Return to the [saved list](http://127.0.0.1:8000/practice/browse/?mode=saved) or [review mistakes](http://127.0.0.1:8000/practice/browse/?mode=retry). The dashboard prioritizes the oldest outstanding mistake, then suggests a fresh exercise.
5. Use **Export progress (CSV)** for a copy of the saved and attempted exercises from your account. The export includes the latest submission time in UTC and omits answers.

Your latest attempt decides whether a question is solved. Accuracy counts all graded attempts. If you first answer incorrectly and then correctly, that gives you **one solved question and 50% accuracy**. Bookmarks and scores stay in the local SQLite database. The web page and API share that data. Terminal rounds have their own temporary score.

![Practice dashboard with eight subjects and per-subject progress](../previews/practice.png)

## Try the REST API

Sign in through CampusKit first. Open the [practice overview](http://127.0.0.1:8000/api/practice/) in the same browser, or [choose Java](http://127.0.0.1:8000/api/practice/?track=java). Follow `next_question` for a question and its current `version`. When a subject is complete this field is null.

Try [the slicing question](http://127.0.0.1:8000/api/practice/slicing-01/) in the browsable API. Submit this JSON in the raw data form if you have never attempted this question. Otherwise replace zero with your current version.

```json
{"answer": 12, "version": 0}
```

The response includes the result, explanation and updated version. A repeated submission with the same version returns 409 and leaves the score unchanged.

| Request | Result |
| --- | --- |
| GET `/api/practice/?track=python` | 200 with your Python totals and suggested exercise |
| GET `/api/practice/slicing-01/` | 200 with the example, hint and version |
| POST `/api/practice/slicing-01/` | 200 with the graded result, or 409 for an outdated form |
| Unknown subject or invalid answer | 400 |
| Missing session or missing CSRF token on a write | 403 |
| Unknown exercise ID | 404 |

For a separate HTTP client, use your own local session and CSRF cookies and send the matching `X-CSRFToken` header on POST. Keep credentials out of Git. See the [request tests](checks/test_api.py), [API views](api.py) and [shared scoring rule](models.py).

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
