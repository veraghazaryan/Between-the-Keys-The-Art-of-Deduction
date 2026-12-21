# INTERVAL — Between the Keys: The Art of Deduction

### Keystroke Biometrics · Machine Learning Research Project

**Vera Ghazaryan** · Author and developer  
**French University in Armenia (UFAR)** · Informatics and Applied Mathematics  
**Academic year:** 2026–2027  
**Mentors:** PhD Varazdat Avetisyan and PhD Varuzhan Baghdasaryan

> Somewhere between pressing one key and releasing another, we leave traces of our identity.

## Brief description

INTERVAL investigates whether machine learning can recognize who is typing from the rhythm of their keystrokes. Using an original, voluntarily collected two-session dataset, the project extracts timing features, compares identification models, and evaluates claimed-identity verification across recording sessions.

The project connects the original data-collection application with an interactive research laboratory, exploratory data analysis and reproducible machine-learning experiments.

## Explore the project

| Resource | Purpose |
| --- | --- |
| [INTERVAL LAB — live platform](https://interval-inference.onrender.com/lab/) | Try identification, verification and simultaneous model comparison |
| [Research & Analytics](https://interval-inference.onrender.com/lab/#methodology) | Experimental protocol and dataset |
| [Exploratory data analysis](https://interval-inference.onrender.com/lab/#eda) | Timing distributions, correlations and data preparation |
| [Model evaluation](https://interval-inference.onrender.com/lab/#research-results) | Cross-session identification and verification results |
| [Identity Explorer](https://interval-inference.onrender.com/lab/#similarity) | Similar profiles and individual model results |
| [Original INTERVAL data collection](https://veraghazaryan.github.io/Between-the-Keys-The-Art-of-Deduction/) | Two-session typing experiment |

The academic Colab notebook and technical report are supplied separately for authorized review. The inference backend is hosted on Render; the original data-collection interface is hosted on GitHub Pages.

## Research design

- 27 retained participants, two recording sessions and six task types per session.
- 324 complete tasks: 162 for Session 1 training and 162 for Session 2 evaluation.
- 1,621 non-overlapping 40-press feature windows: 844 training and 777 evaluation.
- 19 baseline timing features and an enhanced representation of 87 features.
- Identification: Top-1 and Top-3 accuracy. Verification: balanced accuracy, FAR and FRR.

The six task types are warm-up, normal, fast, slow, fixed text and free typing. Hold, gap and flight timings describe different aspects of typing rhythm. The study uses Session 1 for fitting and Session 2 for exploratory cross-session evaluation.

## Model configurations

| Model | Approach |
| --- | --- |
| **ORIGIN** | Random Forest, 19 timing features |
| **VECTOR** | RBF Support Vector Machine, 87 timing features |
| **PRISM** | Shrinkage Linear Discriminant Analysis, whole-task features |
| **RESONANCE** | Weighted rank fusion of ORIGIN, VECTOR and PRISM |
| **PARALLAX** | Interactive comparison of the four configurations; not a separate trained model |

## Original data-collection application

This repository contains the original browser-based typing experiment. Participants use a physical keyboard, complete six tasks per session and return for the second session. The application supports English, Russian and Armenian interface languages; the typing stimuli are in English.

The browser records key-down and key-up timing events and saves completed trials to the configured Supabase backend. The live research laboratory is a separate application.

### Repository structure

| File | Purpose |
| --- | --- |
| `index.html` | Collection interface |
| `style.css` | Visual design |
| `app.mjs` | Participant workflow and typing tasks |
| `recorder.mjs` | Keyboard event recording |
| `backend.mjs` | Backend integration |
| `config.mjs` | Application configuration |
| `backend.sql` | Database schema and registration RPC |
| `export.py` | Dataset export utility |
| `test.html`, `test.mjs` | Isolated mock diagnostics |

### Local development

Serve the existing collection application with a local HTTP server:

```bash
python3 -m http.server 8004
```

Open `http://localhost:8004/`. Database setup and live integration must be performed only in an authorized research environment. The isolated mock diagnostics at `/test.html` do not verify real SQL or trusted keyboard events. Do not export recovery codes or publish raw biometric records.

The collection application is a research prototype. Recovery codes are bearer credentials; the registration RPC is not rate-limited, and the recommended interval between sessions is advisory. Do not treat this application or the live identification demo as a production authentication system.

## Research limitations and privacy

The results describe an enrolled cohort and previously examined Session 2 data. They are exploratory, not evidence of generalization to new users or a fresh independent test. A new recording session would be needed for confirmatory evaluation. Raw biometric timing data and trained artifacts are restricted to authorized academic review; the public research dashboard presents derived statistics and approved display names.

## Acknowledgments

The author thanks mentors **Varazdat Avetisyan** and **Varuzhan Baghdasaryan**, and all volunteers who contributed their typing sessions.

**INTERVAL — The Art of Deduction**  
*Four perspectives. One identity.*
