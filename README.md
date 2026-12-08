# First Gen Resource Finder

## About the Project

As a first-generation college student at the University of Illinois Urbana-Champaign, I understand how difficult it can be to navigate campus resources, especially when you do not know what services are available or where to look.

I created the First Gen Resource Finder to help students discover campus resources by describing what they need help with rather than having to know the name of a specific office or program.

This project was developed for CS 410: Text Information Systems.

## Features

- Natural language search
- BM25 relevance ranking
- Stop word removal
- Query expansion using related terms
- Resource browsing by category
- Direct links to campus websites

## Dataset

The dataset contains 29 campus resources across 13 categories, including academic support, financial assistance, career development, housing, basic needs, and mental health.

Each resource contains a title, category, description, keywords, and website URL.

## Technologies Used

- Python
- Streamlit
- Pandas
- Rank-BM25
- Requests

## Search Implementation

The search engine combines the title, category, description, and keywords of each resource into a searchable document.

BM25 is used to rank resources based on their relevance to a student's query. Stop word removal reduces the influence of common words, while query expansion adds related terms to help retrieve additional relevant resources.

## Evaluation

Three retrieval methods were evaluated using six development queries and eight separate test queries.

### Development Queries

| Method | Precision@3 | MRR@5 | MAP@5 |
| --- | --- | --- | --- |
| Baseline BM25 | 0.4444 | 0.8667 | 0.5933 |
| Stop Word Removal | 0.6667 | 1.0000 | 0.7731 |
| Query Expansion | 0.7778 | 1.0000 | 0.9861 |

### Independent Test Queries

| Method | Precision@3 | MRR@5 | MAP@5 |
| --- | --- | --- | --- |
| Baseline BM25 | 0.3750 | 0.7500 | 0.6424 |
| Stop Word Removal | 0.4167 | 0.7500 | 0.6215 |
| Query Expansion | 0.4167 | 0.7500 | 0.6215 |

Stop word removal improved Precision@3 on both sets of queries. Query expansion improved the development results but did not provide additional improvement on the independent test queries.

## Running the Project

Install the required libraries:

```bash
pip install -r requirements.txt
```

Launch the application:

```bash
python -m streamlit run app.py
```

Run the search evaluation:

```bash
python evaluate.py
```

Check resource links:

```bash
python check_links.py
```

## Project Files

- app.py: Website interface
- search.py: Search and ranking implementation
- resources.csv: Campus resource dataset
- evaluate.py: Retrieval evaluation
- evaluation_results.txt: Experimental results
- check_links.py: Website link validation
- requirements.txt: Required Python libraries

## Limitations and Future Work

The current dataset is relatively small and was manually collected. The query expansion dictionary has limited vocabulary, and relevance judgments were manually assigned.

Future improvements could include expanding the dataset, incorporating semantic search, collecting student feedback, and automatically updating campus resource information.

## Author

Emily Amezcua-Bravo

University of Illinois Urbana-Champaign

Computer Science

This is an independent student project and is not an official university website.