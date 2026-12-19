# Resume-Job Matcher AI

Matches a resume against job descriptions using **TF-IDF + cosine similarity implemented from scratch in pure Python** (standard library only - no scikit-learn needed), extracts skill gaps, and ranks multiple jobs for one resume.

## Problem statement
Job seekers cannot easily tell which roles fit their resume or which required skills they are missing. Keyword counting is noisy; this project weights terms by how distinctive they are across the job set (TF-IDF) and reports both a similarity score and an explicit, actionable skill-gap list.

## Key features
- From-scratch TF-IDF vectorizer (smoothed IDF, L2-normalized sparse vectors) and cosine similarity
- Tokenization with stopword removal
- Skill extraction against a curated vocabulary with aliases (e.g. `JS` -> `javascript`, `Node` -> `node.js`), avoiding substring false positives (`java` is not matched inside `javascript`)
- Skill-gap report: matched vs missing skills per job
- Ranked matching of one resume against many jobs
- CLI with human-readable or JSON output; fictional sample data included
- Interactive browser demo (`demo/index.html`) running the same algorithm in vanilla JS - this is the runnable demo/screenshot substitute; open it in any browser, no server needed
- Optional Streamlit UI (`app_streamlit.py`, clearly optional and not part of the tested core)

## Tech stack
Python 3.10+ standard library only for the core. Vanilla HTML/CSS/JS for the demo page. Optional: Streamlit.

## Installation
No installation or dependencies for the core:
```bash
git clone <this-repo> && cd resume-job-matcher-ai
```

## Setup / run
```bash
# Rank the bundled fictional sample jobs against sample resume 0
python3 -m src.cli
python3 -m src.cli --resume-index 1 --json
# Your own files
python3 -m src.cli --resume my_resume.txt --jobs my_jobs.json
# Tests (zero installs)
python3 -m unittest discover -s tests -v
# Browser demo: open demo/index.html
# Optional Streamlit UI: pip install streamlit && streamlit run app_streamlit.py
```
`my_jobs.json` format: `[{"id":"1","title":"Role","description":"..."}]`

## Folder structure
```
src/text.py       tokenization + stopwords
src/tfidf.py      TF-IDF vectorizer + cosine similarity
src/skills.py     skill vocabulary, extraction, gap analysis
src/matcher.py    rank_jobs() / match_score() API
src/cli.py        command-line interface
data/sample_data.json   fictional sample resumes + jobs
demo/index.html   interactive browser demo (vanilla JS)
app_streamlit.py  OPTIONAL Streamlit UI
tests/test_matcher.py
```

## API (Python)
```python
from src.matcher import rank_jobs, match_score
results = rank_jobs(resume_text, [{"id": "1", "title": "Dev", "description": "..."}])
for r in results: print(r.title, r.score_percent, r.missing_skills)
print(match_score(resume_text, job_text).to_dict())
```
There is no HTTP API / database in this project; inputs are text/JSON files.

## Sample data
`data/sample_data.json` contains fictional resumes and job descriptions, labelled as sample data. No real personal data is included.

## Future improvements
- PDF/DOCX resume parsing, stemming/lemmatization, embeddings-based semantic matching, larger skill taxonomy, weighted required-vs-nice-to-have skills.

## License
MIT - see [LICENSE](LICENSE). Copyright (c) 2026 Khushal Gehlot.
