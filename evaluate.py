from rank_bm25 import BM25Okapi
from search import data, documents, search_resources
import re

# Original test queries and expected relevant resources
test_queries = {
    "I need help finding an internship": [
        "The Career Center",
        "Engineering Career Services",
        "CareerSpring"
    ],
    "I can't afford groceries": [
        "Food Resources for Illini Students",
        "Orange Room Food Pantry",
        "Basic Needs Coordination"
    ],
    "I'm struggling with calculus": [
        "Center for Academic Resources in Engineering",
        "Tutoring at Illinois",
        "Jeffries Center"
    ],
    "My laptop broke": [
        "Laptop Loaner Program",
        "Media Commons Loanable Technology"
    ],
    "I need help paying tuition": [
        "Office of Student Financial Aid",
        "Illinois Commitment",
        "Illinois Promise",
        "University Bursar"
    ],
    "I'm feeling overwhelmed and stressed": [
        "Counseling Center"
    ]
}

# New queries that were not used to develop the search engine
new_queries = {
    "Where can I get free meals on campus?": [
        "Food Resources for Illini Students",
        "Orange Room Food Pantry",
        "Basic Needs Coordination"
    ],
    "I cannot pay my university bill": [
        "University Bursar",
        "Office of Student Financial Aid"
    ],
    "Where can I get feedback on my paper?": [
        "Writers Workshop"
    ],
    "I want to get involved in undergraduate research": [
        "Office of Undergraduate Research"
    ],
    "I need help understanding my rental agreement": [
        "Off Campus Community Living",
        "Student Legal Services"
    ],
    "Where can I borrow a computer?": [
        "Laptop Loaner Program",
        "Media Commons Loanable Technology"
    ],
    "I want to study in another country": [
        "Illinois Abroad"
    ],
    "How can I prepare for a job interview?": [
        "The Career Center",
        "Engineering Career Services",
        "CareerSpring"
    ]
}

# Original BM25 without stop word removal
def basic_tokenize(text):
    return re.findall(r"\b\w+\b", text.lower())


baseline = BM25Okapi([
    basic_tokenize(doc) for doc in documents
])


def baseline_search(query):
    scores = baseline.get_scores(basic_tokenize(query))
    results = data.copy()
    results["score"] = scores
    results = results[results["score"] > 0]
    results = results.sort_values("score", ascending=False)

    return results.head(5)["title"].tolist()


# Calculate precision at k
def precision_at_k(results, relevant, k=3):
    matches = sum(title in relevant for title in results[:k])
    return matches / k


# Find the rank of the first relevant result
def reciprocal_rank(results, relevant):
    for i, title in enumerate(results[:5], start=1):
        if title in relevant:
            return 1 / i
    return 0


# Calculate average precision at 5
def average_precision(results, relevant):
    matches = 0
    total = 0

    for i, title in enumerate(results[:5], start=1):
        if title in relevant:
            matches += 1
            total += matches / i

    return total / len(relevant)


# Evaluate a search method using the given queries
def evaluate(search_function, queries=test_queries):
    precision = []
    rr = []
    ap = []

    for query, relevant in queries.items():
        results = search_function(query)

        precision.append(precision_at_k(results, relevant))
        rr.append(reciprocal_rank(results, relevant))
        ap.append(average_precision(results, relevant))

        print(f"\nQuery: {query}")
        print(f"Results: {results}")

    print("\nEvaluation Results")
    print(f"Precision@3: {sum(precision) / len(precision):.4f}")
    print(f"MRR@5: {sum(rr) / len(rr):.4f}")
    print(f"MAP@5: {sum(ap) / len(ap):.4f}")


# Evaluate the original development queries
print("DEVELOPMENT QUERIES")

print("\nBASELINE BM25")
evaluate(baseline_search)

print("\nBM25 WITH STOP WORD REMOVAL")
evaluate(lambda query: search_resources(
    query, expand=False
)["title"].tolist())

print("\nBM25 WITH QUERY EXPANSION")
evaluate(lambda query: search_resources(
    query, expand=True
)["title"].tolist())


# Evaluate the search methods on new queries
print("\nINDEPENDENT TEST QUERIES")

print("\nBASELINE BM25")
evaluate(baseline_search, new_queries)

print("\nBM25 WITH STOP WORD REMOVAL")
evaluate(lambda query: search_resources(
    query, expand=False
)["title"].tolist(), new_queries)

print("\nBM25 WITH QUERY EXPANSION")
evaluate(lambda query: search_resources(
    query, expand=True
)["title"].tolist(), new_queries)