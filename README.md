# AI-Powered Scholarship Recommendation System

## Current status

**In Development (starter).** An eligibility check for deadlines, citizenship criteria, academic level, and missing application documents.

## Project overview

Match students with relevant scholarships using eligibility, academic interests, and deadlines.

## Problem statement

Applicants spend time reviewing programs that look relevant but exclude them or require missing documents.

## Research objectives

Filter on explicit eligibility first, rank relevant opportunities, and explain deadlines and missing requirements.

## Proposed methodology

1. Build a source-attributed catalog from official scholarship listings.
2. Extract only consented profile attributes and normalize eligibility rules.
3. Apply eligibility and deadlines, then rank candidates by research-interest similarity.
4. Explain ranking, missing documents, and source freshness in an applicant dashboard.

## Technology stack

The current starter uses Python 3.10+ and the standard library. Proposed stack: Python, Sentence Transformers, Hugging Face, FastAPI, PostgreSQL, Streamlit or React.

## Dataset sources

Track official program URLs, eligibility terms, and retrieval dates. Test with synthetic applicant profiles. Avoid storing applicant documents in the repository.

- [Erasmus Mundus Joint Masters](https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/erasmus-mundus-joint-masters)
- [DAAD scholarship database](https://www.daad.de/en/studying-in-germany/scholarships/)

## Installation and checks

With Python 3.10 or later, clone the repository and run from its root.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

The starter needs no external packages or downloaded data.

## Planned features

- Catalog collection
- CV extraction
- eligibility filters
- semantic ranking
- deadlines
- missing requirements
- explainable recommendations
- dashboard

## Development roadmap

1. Document dataset access and create a reproducible split.
2. Implement and evaluate the baseline pipeline.
3. Compare proposed methods and record limitations.
4. Publish reproducible findings and a demo after validation.

## Evaluation metrics

Measure eligibility violation rate, NDCG@k on reviewed matches, expired-listing rate, and the usefulness of ranking explanations.

## Limitations

The starter evaluates normalized rules. CV extraction, semantic ranking, integrations, and personalized dashboards remain planned.

## Future improvements

A recommendation prototype that tells applicants why a program matched and which documents they need. Improves discovery of international education opportunities for students with different backgrounds.
