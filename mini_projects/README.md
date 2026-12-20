# CampusKit

A collection of 23 small projects for students learning backend development and computer science. The Django apps share one login, one SQLite database and one local development server. All examples are AI-assisted learning projects.

| Collection | Projects | Start here |
| --- | --- | --- |
| Django and REST Framework | 5 student apps with a shared login and two REST APIs | [Set up the web apps](#start-on-windows) · [Build a Django feature](BUILD.md) |
| Python | 3 networking and 3 operating systems simulators | [Run worked examples](simulations/README.md) |
| Java | 6 programs covering graphs, heaps, indexing, queues, bills and memory | [Run Java source files](java/README.md) |
| C++ | 6 programs covering streaming, routes, intervals, matching, trees and resource safety | [Build C++17 examples](cpp/README.md) |

![CampusKit home with interview practice, four student tools and two simulation sections](previews/campus.png)

## Start on Windows

From the repository root in **Command Prompt** with Python 3.11–3.13 installed, run the following commands.

```bat
cd mini_projects
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py runserver
```

## Start on Linux or macOS

```sh
cd mini_projects
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open [CampusKit](http://127.0.0.1:8000/) and choose **Create an account**. There are no shared credentials. Run `python manage.py test` in an activated environment or `.venv\Scripts\python manage.py test` on Windows. The tests use a separate database.

## Try a populated dashboard

Create an account named `demo` through the web app with a password you choose. In an activated environment run `python manage.py load_demo demo` and refresh the homepage. On Windows you can use `.venv\Scripts\python manage.py load_demo demo`. You should see one follow-up, ₹158.25 in monthly expenses and eight revision cards. The examples cover Python, Django, REST, Java, C++, DSA, networks and OS. The command leaves shared rooms available and refuses to overwrite existing records. Use another empty account by substituting its username.

## Projects

| App | Try this | Code |
| --- | --- | --- |
| [Interview practice](http://127.0.0.1:8000/practice/) | Work through an example, save a difficult question, retry it and export your results. | [Quiz and API guide](practice/README.md) |
| [Applications](http://127.0.0.1:8000/applications/) | Save a Python internship, change the stage and filter by company. | [Views](applications/views.py) |
| [Expenses](http://127.0.0.1:8000/spending/) | Add ₹25.25 and ₹0.10. Check that the monthly total is ₹25.35, then export a CSV. | [Monthly statements](spending/views.py) |
| [Revision cards](http://127.0.0.1:8000/recall/) | Write a question, reveal the answer and see how its next due date changes. | [Scheduling rule](recall/models.py) |
| [Rooms](http://127.0.0.1:8000/rooms/) | Reserve tomorrow at 13:00. A second account can see the slot is taken without seeing your name. | [Database constraints](rooms/models.py) |

## Interview practice

[Try the interview practice bank](practice/README.md) with 1,000 exercises covering 40 concepts across eight subjects. [Use Django to save your progress](practice/README.md#save-progress-in-django) or [submit an answer with the REST API](practice/README.md#try-the-rest-api). From this directory, run `python -m practice --item slicing-01` for a first exercise or `python -m practice --list` to see the tracks.

## Computer science simulations

The [six Python simulators](simulations/README.md) cover IPv4 addressing, fragmentation, route selection, CPU scheduling, page replacement and disk movement. Use the [web lab](http://127.0.0.1:8000/lab/) without signing in or run them at the command line with no packages installed.

## Try the REST API

Sign in through the web interface, then open the [browsable jobs API](http://127.0.0.1:8000/api/jobs/). The [viewset](applications/api.py) and HTML tracker use the same table. Use the HTML form inside the browsable API to create a job, or submit this JSON in the raw data tab.

```json
{"company":"Example Labs","role":"Python intern","stage":"applied","notes":"Prepare a Django demo"}
```

| Method | URL | Expected response |
| --- | --- | --- |
| POST | `/api/jobs/` | 201 with generated ID |
| GET | `/api/jobs/?stage=applied&search=python` | 200 with count, next, previous and up to 20 results |
| GET | `/api/jobs/<id>/` | 200 with the job |
| PUT | `/api/jobs/<id>/` | 200 after replacing fields including company and role |
| PATCH | `/api/jobs/<id>/` | 200 after updating selected fields, e.g. `{"stage":"offer"}` |
| DELETE | `/api/jobs/<id>/` | 204 with no body |

Replace `<id>` with the returned integer. Stages are `saved`, `applied`, `interview`, `offer` and `closed`. Invalid data returns 400. A missing session or a missing CSRF token on a write returns 403. Another user's job returns 404. With a separate HTTP client, send the signed-in session and CSRF cookies plus the matching `X-CSRFToken` header on writes. See the [executable request examples](applications/test_api.py).

## Boundaries

Run on localhost with fictional data. Each account has its own records, except for shared room availability. Anyone with filesystem access to the local database can inspect it. Debug mode and the generated local key are for development. Keep the SQLite database, key and virtual environment out of Git. The project uses Indian Standard Time.

## Run checks

Run these inside `mini_projects`. The full suite needs the Python packages above, JDK 17+ and a C++17 compiler named `g++`. You can set `CXX` to another compatible executable. Java and C++ builds use a temporary directory.

| Command | What it runs |
| --- | --- |
| `python check.py` | The full default suite, including migration checks and all three languages |
| `python check.py web` | Django, REST API and simulation tests |
| `python check.py simulations` | Python simulations only, using the standard library |
| `python check.py java` | Compile Java and run assertion suites, demos and invalid inputs |
| `python check.py cpp` | Compile C++17 and run assertion suites, demos and invalid inputs |
| `python check.py browser` | Optional end-to-end tests with the extra setup below |

## Optional browser checks

With the virtual environment active, run the following from `mini_projects`.

```sh
python -m pip install playwright
python -m playwright install chromium
python manage.py test browser_checks
```

You can set `CHROMIUM_BIN` to the path of an existing Chromium executable. These tests run a temporary local server, use a separate test database and exercise the student workflow, mobile layout, practice retries and CSV downloads.
