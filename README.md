# First Gen Resource Finder

[Live Website](https://uiuc-first-gen-resource-finder.streamlit.app/)

## About the Project

As a first-generation college student at the University of Illinois Urbana-Champaign, I understand how difficult it can be to navigate campus resources, especially when you do not know what services are available or where to look.

I created the First Gen Resource Finder to help students discover campus resources by describing what they need help with rather than having to know the name of a specific office or program.

Although this project was inspired by my experience as a first-generation student, it is designed to be useful for all students navigating university life.

This project was developed for CS 410: Text Information Systems.

## Features

- Natural language search
- BM25 relevance ranking
- Stopword removal
- Query expansion using related terms and phrases
- Relevance score filtering
- Resource browsing by category
- Suggested search questions
- Direct links to campus resources
- Automated website link validation

## Example Search Queries

Students can search using everyday questions such as:

- What happens if I fail a class?
- Can I graduate early?
- Where can I get free professional headshots?
- Can I rent an iOLab?
- How do I track campus buses?
- Can I eat at ISR if I live at Allen?
- Where can I meet other first-generation students?
- How do I make friends without joining Greek life?
- Where can I get free software?
- Can I take summer classes at a community college?

## Dataset

The dataset contains 102 manually collected resources covering academic support, financial assistance, career development, housing, transportation, basic needs, cultural communities, mental health, technology, and other aspects of student life.

Each resource contains five fields:

- Title
- Category
- Description
- Keywords
- Website URL

Resources were selected based on common student needs, personal experiences, and questions students may have throughout their college experience.

The dataset includes both university resources and relevant external services.

## Technologies Used

- Python
- Streamlit
- Pandas
- Rank-BM25
- Requests
- Git and GitHub
- Streamlit Community Cloud

## Search Implementation

The search engine combines the title, category, description, and keywords of each resource into a searchable document.

### BM25 Ranking

BM25 ranks resources based on their relevance to a student's search query. It considers term frequency, inverse document frequency, and document length.

### Stopword Removal

Common words that provide little information about a student's needs are removed during tokenization. This reduces the influence of words such as "I," "the," and "can" on search rankings.

### Query Expansion

A manually developed dictionary adds related terms and phrases to help address vocabulary differences between student questions and university resource descriptions.

For example, a search involving a broken laptop may be expanded using terms related to computers, technology, and equipment assistance.

### Relevance Score Filtering

The final search engine removes results with scores below 40% of the highest relevance score for a given query. This is intended to reduce the number of weakly related resources displayed to students.

## Evaluation

Four retrieval configurations were evaluated:

1. Baseline BM25
2. BM25 with stopword removal
3. BM25 with stopword removal and query expansion
4. Final search engine with relevance score filtering

The evaluation included six development queries, eight previously evaluated queries, and twenty additional evaluation queries.

In total, 34 queries were evaluated across four configurations, resulting in 136 query executions.

Relevant resources were manually assigned to each query before the final evaluation was conducted.

### Evaluation Metrics

- Precision@3: Proportion of the first three results that are relevant.
- MRR@5: Measures how early the first relevant resource appears within the first five results.
- MAP@5: Measures the ranking quality of relevant resources within the first five results, averaged across queries.
- Hit@1: Proportion of queries where the first result is relevant.

### Development Queries

| Method | Precision@3 | MRR@5 | MAP@5 | Hit@1 |
| --- | --- | --- | --- | --- |
| Baseline BM25 | 0.4444 | 0.5833 | 0.4787 | 0.3333 |
| BM25 + Stopwords | 0.7222 | 1.0000 | 0.8750 | 1.0000 |
| BM25 + Expansion | 0.7778 | 1.0000 | 0.9444 | 1.0000 |
| Final Search Engine | 0.7222 | 1.0000 | 0.8611 | 1.0000 |

### Previous Test Queries

| Method | Precision@3 | MRR@5 | MAP@5 | Hit@1 |
| --- | --- | --- | --- | --- |
| Baseline BM25 | 0.2083 | 0.4271 | 0.3264 | 0.2500 |
| BM25 + Stopwords | 0.3333 | 0.6562 | 0.4757 | 0.5000 |
| BM25 + Expansion | 0.3333 | 0.6562 | 0.5278 | 0.5000 |
| Final Search Engine | 0.3333 | 0.6562 | 0.5278 | 0.5000 |

### Additional Evaluation Queries

| Method | Precision@3 | MRR@5 | MAP@5 | Hit@1 |
| --- | --- | --- | --- | --- |
| Baseline BM25 | 0.2667 | 0.6042 | 0.5451 | 0.5000 |
| BM25 + Stopwords | 0.3000 | 0.8042 | 0.6972 | 0.7500 |
| BM25 + Expansion | 0.3167 | 0.7792 | 0.7097 | 0.7000 |
| Final Search Engine | 0.3167 | 0.7792 | 0.7097 | 0.7000 |

### Discussion of Results

The final search engine performed better than baseline BM25 across all four evaluation metrics on the additional evaluation queries.

MAP@5 increased from 0.5451 to 0.7097, representing a relative improvement of approximately 30.2%. The percentage of queries returning a relevant resource as the first result increased from 50% to 70%.

Stopword removal produced the largest overall improvement. Query expansion further improved Precision@3 and MAP@5, although it slightly decreased MRR@5 and Hit@1 compared to stopword removal alone.

Relevance score filtering reduced the number of weaker results displayed without changing the measured performance on the additional evaluation queries. However, it reduced performance on the development queries by removing some relevant resources.

One limitation observed during testing was vocabulary mismatch. For example, a question about learning how to manage a team did not retrieve the Illinois Leadership Center, despite the resource being included in the dataset.

These results demonstrate both the benefits and limitations of traditional information retrieval techniques when applied to natural language student questions.

The complete experimental results are available in `evaluation_results.txt`.

## Link Validation

An automated link checker was developed to identify inaccessible resource websites.

The checker includes request retries, timeout handling, redirect support, and separate reporting for blocked, broken, and unverified links.

The latest validation produced the following results:

| Status | Number of Resources |
| --- | --- |
| Total Resources | 102 |
| Working Links | 100 |
| Blocked Requests | 1 |
| Broken Links Detected | 0 |
| Unverified Links | 1 |
| Automated Verification Rate | 98.0% |

The University Bursar returned an HTTP 403 response, while the Krannert Art Museum website returned an SSL certificate verification error. These responses do not necessarily indicate that the websites are inaccessible through a regular browser.

## Running the Project

Clone the repository:

```bash
git clone https://github.com/emilya707/first-gen-resource-finder.git
cd first-gen-resource-finder
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Launch the application:

```bash
python -m streamlit run app.py
```

Run the search evaluation and save the results:

```bash
python evaluate.py | tee evaluation_results.txt
```

Check resource links:

```bash
python check_links.py
```

## Project Files

| File | Description |
| --- | --- |
| app.py | Streamlit website interface |
| search.py | Search and ranking implementation |
| resources.csv | Campus resource dataset |
| evaluate.py | Retrieval evaluation |
| evaluation_results.txt | Experimental results |
| check_links.py | Automated website link validation |
| requirements.txt | Required Python libraries |
| .streamlit/config.toml | Website appearance configuration |
| .gitignore | Files excluded from version control |
| README.md | Project documentation |

## Limitations and Future Work

The dataset was manually collected and does not represent every resource available to students at UIUC.

The query expansion dictionary has limited vocabulary and may not recognize every way a student describes a problem. BM25 also relies on lexical matching, which can make it difficult to retrieve resources when a query uses unfamiliar terminology.

The relevance judgments were manually assigned and may not include every potentially relevant resource. The additional evaluation questions were developed with knowledge of the dataset rather than collected from independent student participants.

Future improvements could include:

- Incorporating semantic search to better understand student questions.
- Combining BM25 with embedding-based retrieval.
- Collecting feedback from students.
- Conducting usability testing with first-generation students.
- Supporting multilingual search.
- Automatically updating campus resource information.
- Improving relevance filtering.
- Expanding the dataset to include additional student services.

## Author

Emily Amezcua-Bravo

University of Illinois Urbana-Champaign

Computer Science

CS 410: Text Information Systems

## Disclaimer

This is an independent student project and is not an official University of Illinois website.

The application is intended to help students discover resources rather than provide personalized academic, financial, medical, or legal advice. Students should consult the linked university offices for official information, policies, and eligibility requirements.

## Tutorial Presentation

Watch the video demonstration of the First Gen Resource Finder, including its features, technical implementation, and evaluation results.

[Watch the Tutorial on Illinois Media Space](https://mediaspace.illinois.edu/media/t/1_eqr95hn1)
