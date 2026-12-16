# Interval • Between the Keys

Can we recognise someone on a return visit using only the timing of their keystrokes?

| Study | Accounts | Test tasks | First guess | Top three |
|---|---:|---:|---:|---:|
| [Original CSV only](RawOnly.ipynb) | 8 | 48 | 68.8% | 100% |
| [Expanded experiment](Interval.ipynb) | 27 | 162 | 51.2% | 71.0% |

These cohorts overlap and differ in difficulty. The expanded experiment uses a previously processed supplement. Two eligible accounts share a pseudonym. The target is an account, and the number of distinct people is uncertain.

## Run on Ubuntu with Python 3.12

From this directory, run the following commands. Only load models you trained or trust.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python server.py
```

Open http://127.0.0.1:8765 and type 40 keys. The private package includes the trained expanded model. A GitHub checkout requires the training step below first. The original multilingual collector lives at the repository root. The private package also includes a standalone copy in collector with blank database configuration. Serve only that folder separately for collection. Never expose the study directory through a static file server.

## Reproduce the analysis

Create private/ and put the original Supabase trial export there as raw.csv. Columns are participant_id, session, task_order, mode, payload and received_at. Each payload contains an events array. The expanded analysis also reads private/supplement.json (the later Interval_trials_clean.json). Both inputs and the trained model stay off GitHub. Use RawOnly.ipynb for a new complete CSV.

```sh
python -m pip install jupyterlab
python -m jupyter lab
```

Run one notebook from top to bottom. Each run replaces the local model and figures. Restart the Python server afterwards. Codes are assigned in sorted account order within a run and can change between runs. The server uses rhythm.py, which mirrors the notebook function. The demo sends only timings to localhost. It cannot reject unknown users. No new entries go to Supabase from the demo.

## Reading guide

Read the report and open defense.html in a browser for the oral presentation. The notebook follows the question, data, evaluation, features, modeling and experimentation approach in [Daniel Bourke’s example](https://github.com/mrdbourke/zero-to-mastery-ml/blob/master/section-3-structured-data-projects/end-to-end-heart-disease-classification.ipynb).
