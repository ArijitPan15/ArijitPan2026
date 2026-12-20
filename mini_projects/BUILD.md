# How to build a Django mini-project

Use the [application tracker](applications/) as a working example. Start with [the setup guide](README.md). Run the commands below inside `mini_projects` with your virtual environment active.

## 1. Choose one user action

A student wants to save a job and see its current stage. Decide what success means. After saving once, the student can open the tracker again and see the job. A second account cannot open, edit or delete that job.

## 2. Follow one record through the code

| Step | File | Responsibility |
| --- | --- | --- |
| Define the data | [models.py](applications/models.py) | An application belongs to one user. It has a role, company, stage, optional follow-up date and notes. |
| Accept input | [forms.py](applications/forms.py) | A ModelForm lists the fields that a student can edit. It checks dates, required fields and choices. |
| Route the request | [Project URLs](campus/urls.py) and [app URLs](applications/urls.py) | Django strips the `applications/` prefix and passes an optional integer ID to the view. |
| Save or display | [views.py](applications/views.py) | A GET reads records for the signed-in user. A valid POST gets its owner from the session, saves and redirects. |
| Show feedback | [Template](templates/applications.html) | The form renders errors and the list shows matching applications. A CSRF token accompanies writes. |
| Serve JSON | [api.py](applications/api.py) | The serializer describes the JSON fields. The viewset enforces ownership and handles CRUD operations. |
| Prove the behaviour | [HTML tests](applications/tests.py) and [API tests](applications/test_api.py) | The checks include successful writes, wrong dates, cross-account access, CSRF, filters and pagination. |

A detail that matters is how the owner is assigned. The HTML view uses this pattern after validating the form.

```python
job = form.save(commit=False)
job.owner = request.user
job.save()
```

Here `commit=False` means Django builds the model instance before writing it to the database. The API has the same rule in `perform_create`. Reading and editing need protection too, so both paths look up records through a queryset filtered by the current user.

## 3. Try a change you can verify

An example extension is a **Screening** stage between Applied and Interview. On a new branch, plan to add `SCREENING = "screening", "Screening"` to the Stage class in the model. In [the API test class](applications/test_api.py), add a test like this one.

```python
def test_screening_filter(self):
    response = self.client.post(
        self.url, {**self.data, "stage": "screening"}, format="json"
    )
    self.assertEqual(response.status_code, 201)
    result = self.client.get(self.url + "?stage=screening")
    self.assertEqual(result.data["count"], 1)
    self.assertEqual(result.data["results"][0]["stage"], "screening")
```

Run the test before changing the model to see it fail. Then make the model change, create the migration and run the checks.

```sh
python manage.py makemigrations applications
python manage.py migrate
python manage.py test applications
python check.py web
```

In the browser, create a role in the Screening stage. Verify that both the HTML stage selector and the JSON filter find it. Update the stage list in the README. The example is an exercise, so the shipped tracker retains its original five stages.

## 4. Publish a reviewable change

Start the branch before editing. Review each file before staging. These commands assume your clone uses an origin remote and your working directory is `mini_projects`.

```sh
git switch -c feature/screening-stage
```

After making and checking the changes, run the following.

```sh
git status --short
git diff
git add applications/models.py applications/test_api.py applications/migrations/ README.md
git diff --cached --check
git diff --cached
git commit -m "Add screening to job stages and cover filtered API results"
git push -u origin feature/screening-stage
```

Open the branch on GitHub, review the comparison and merge through a pull request after the checks pass. Keep private data, local keys, database files and build outputs out of the commit. A useful commit tells another developer which behaviour changed and how to verify it.
