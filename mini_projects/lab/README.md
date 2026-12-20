# Lab notebook

Run a controlled experiment with any of the [twelve simulators](../simulations/README.md). Save two input sets, compare the measurements and explain the difference in your own words.

## Start with page replacement

Follow the [CampusKit setup](../README.md#start-on-windows). If you already have a copy, run `python manage.py migrate` from the activated environment before starting the server. Sign in with your local account to save results.

1. Open [Page replacement](http://127.0.0.1:8000/lab/pages/). Keep FIFO and the sample sequence. With three frames the simulation reports nine faults.
2. Choose **Save this result**. Enter **FIFO with three frames**, optionally add an observation, and save.
3. Change just the frame count to four. Click **Calculate**, then save as **FIFO with four frames**.
4. Open [Notebook](http://127.0.0.1:8000/lab/notebook/). On the three-frame run choose **Compare**, pick the four-frame run and click **Compare results**.
5. The new run has ten faults. The difference is **+1**. Compare the eviction traces by opening the two run titles. This is an example of Belady’s anomaly. Repeat the experiment with LRU.

![Two saved FIFO runs with one extra fault after adding a frame](../previews/compare.png)

## What is saved

A run contains the simulator name, validated inputs, a title, an optional observation, the original summary and the time it was created. Titles must be unique within each account and simulator. Saving a run again with the same title leaves the original intact.

- **Replay** recalculates from the saved inputs. The page shows the original summary if the result has changed.
- **Compare** uses the current code for both runs and calculates B minus A. It only offers runs from the same simulator and account. Read **Changed inputs** before interpreting the measurements.
- **Remove** asks for confirmation in the web interface. Deleting a record also removes its note.
- **Search** matches a title or note. Filter by simulator to narrow the list.

Use fictional data. The calculator uses GET parameters that can appear in browser history. Saved records are in the local SQLite database. The application restricts them by account, but anyone with access to the database file can read them.

## Use the REST API

Sign in through the web app and open the [notebook API](http://127.0.0.1:8000/api/notebook/) in the same browser. Submit this JSON in the raw data form.

```json
{
  "tool": "skyline",
  "title": "Find the widest useful span",
  "notes": "The two middle bars support a rectangle of height five.",
  "inputs": {"heights": "2 1 5 6 2 3"}
}
```

A successful POST returns 201, the generated ID and a summary of 10 square units. Replace `<id>` in the paths below with the returned ID. With a separate client such as Postman, send the local session and CSRF cookies and the matching `X-CSRFToken` header for writes. Keep those values private.

| Method | Path | Result |
| --- | --- | --- |
| GET | `/api/notebook/?tool=skyline&q=span` | Ten results per page, newest first |
| POST | `/api/notebook/` | Save one run and calculate its summary |
| GET | `/api/notebook/<id>/` | Inspect the original record |
| GET | `/api/notebook/<id>/replay/` | Recalculate area 10, width 2 and height 5 |
| DELETE | `/api/notebook/<id>/` | Permanently remove this record and return 204 |

Invalid inputs and duplicate titles return 400. Missing sessions or CSRF checks on writes return 403. An absent or inaccessible ID returns 404. Existing runs are immutable. Save a new title for an alternate input.

## Follow the code

The [catalog](catalog.py) and [workshop forms](workshops.py) call the same Python models as the command line. The [Django model](models.py) stores cleaned inputs. The [HTML views](notebook.py) and [REST viewset](api.py) scope queries to the signed-in user. Try `python manage.py test lab` to run the simulator integration, storage, access and comparison tests.
