from rank_bm25 import BM25Okapi
from search import data, documents, bm25, tokenize
from search import expand_query, search_resources
import re

# Original development queries
development_queries = {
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

# Previously evaluated test queries
previous_queries = {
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

# Additional evaluation queries
# Relevant resources are assigned before running the experiment
evaluation_queries = {
    "My landlord refuses to fix my apartment": [
        "Off Campus Community Living",
        "Student Legal Services"
    ],
    "I want to learn how to manage a team": [
        "Illinois Leadership Center"
    ],
    "Where can I find sources for my history essay?": [
        "Library Research Consultations",
        "University Library"
    ],
    "I need extra time on tests because of a disability": [
        "Disability Resources and Educational Services"
    ],
    "How can I replace my stolen identification card?": [
        "i-card Programs"
    ],
    "I want to learn more about Indigenous cultures": [
        "Native American House"
    ],
    "Where can I borrow a microphone for a video project?": [
        "Media Commons Loanable Technology"
    ],
    "I am interested in changing from biology to engineering": [
        "Grainger Engineering Changing Majors",
        "Intercollegiate Transfer and Major Declaration",
        "Academic Advising"
    ],
    "Where can I find information about my visa?": [
        "International Student and Scholar Services"
    ],
    "How do I find out what prerequisites a course has?": [
        "Course Explorer"
    ],
    "Where can I find support as a military veteran?": [
        "Chez Veterans Center"
    ],
    "I need somewhere to work on a group presentation": [
        "Grainger Library Group Study Rooms",
        "University Library Study Space Directory"
    ],
    "My family cannot afford my college expenses": [
        "Office of Student Financial Aid",
        "Illinois Commitment",
        "Illinois Promise"
    ],
    "I want to practice swimming between classes": [
        "Campus Recreation"
    ],
    "Where can I find information about campus parking permits?": [
        "Campus Parking"
    ],
    "I want to volunteer with other students": [
        "Student Engagement",
        "OneIllinois"
    ],
    "Where can I learn about student rights and responsibilities?": [
        "University Student Code"
    ],
    "I want to download Microsoft Excel on my laptop": [
        "University WebStore"
    ],
    "Where can I find affordable materials for my courses?": [
        "Course Affordability Resources"
    ],
    "I need to talk to someone about feeling homesick": [
        "Counseling Center",
        "Belonging at Illinois"
    ]
}

# Basic tokenizer without stopword removal
def basic_tokenize(text):
    return re.findall(r"\b\w+\b", text.lower())


# Build the baseline BM25 index
baseline = BM25Okapi([
    basic_tokenize(doc) for doc in documents
])


# Rank resources using the selected index and query tokens
def rank_results(index, tokens, k=5):
    if not tokens:
        return []

    scores = index.get_scores(tokens)

    results = data.copy()
    results["score"] = scores

    results = results[results["score"] > 0]
    results = results.sort_values(
        "score", ascending=False
    )

    return results.head(k)["title"].tolist()


# Baseline BM25
def baseline_search(query):
    return rank_results(
        baseline,
        basic_tokenize(query)
    )


# BM25 with stopword removal
def stopword_search(query):
    return rank_results(
        bm25,
        tokenize(query)
    )


# BM25 with query expansion but without score filtering
def expansion_search(query):
    return rank_results(
        bm25,
        expand_query(query)
    )


# Complete search engine used by the website
def final_search(query):
    return search_resources(
        query,
        top_k=5,
        expand=True
    )["title"].tolist()


# Calculate precision at k
def precision_at_k(results, relevant, k=3):
    matches = sum(
        title in relevant for title in results[:k]
    )

    return matches / k


# Calculate reciprocal rank at k
def reciprocal_rank(results, relevant, k=5):
    for i, title in enumerate(results[:k], start=1):
        if title in relevant:
            return 1 / i

    return 0


# Calculate average precision at k
def average_precision(results, relevant, k=5):
    matches = 0
    total = 0

    for i, title in enumerate(results[:k], start=1):
        if title in relevant:
            matches += 1
            total += matches / i

    return total / min(len(relevant), k) if relevant else 0


# Check that all expected resources exist in the dataset
def validate_queries(queries):
    titles = set(data["title"])

    for query, relevant in queries.items():
        for title in relevant:
            if title not in titles:
                raise ValueError(
                    f"Missing resource: {title}"
                )


# Evaluate one search configuration
def evaluate(search_function, queries):
    precision = []
    rr = []
    ap = []
    top_one = []
    no_results = 0

    for query, relevant in queries.items():
        results = search_function(query)

        precision.append(
            precision_at_k(results, relevant)
        )

        rr.append(
            reciprocal_rank(results, relevant)
        )

        ap.append(
            average_precision(results, relevant)
        )

        top_one.append(
            int(bool(results) and results[0] in relevant)
        )

        if not results:
            no_results += 1

        print(f"\nQuery: {query}")
        print(f"Expected: {relevant}")
        print(f"Retrieved: {results}")

    count = len(queries)

    metrics = {
        "P@3": sum(precision) / count,
        "MRR@5": sum(rr) / count,
        "MAP@5": sum(ap) / count,
        "Hit@1": sum(top_one) / count,
        "No Results": no_results
    }

    print("\nEvaluation Results")

    for metric, value in metrics.items():
        print(f"{metric}: {value:.4f}")

    return metrics


# Search configurations being compared
methods = {
    "Baseline BM25": baseline_search,
    "BM25 + Stopwords": stopword_search,
    "BM25 + Expansion": expansion_search,
    "Final Search Engine": final_search
}


# Evaluate all configurations on each query set
query_sets = {
    "Development Queries": development_queries,
    "Previous Test Queries": previous_queries,
    "Additional Evaluation Queries": evaluation_queries
}

all_results = {}

print(f"Dataset size: {len(data)} resources")

for set_name, queries in query_sets.items():
    validate_queries(queries)

    print("\n" + "=" * 70)
    print(set_name.upper())
    print(f"Number of queries: {len(queries)}")
    print("=" * 70)

    all_results[set_name] = {}

    for method_name, search_function in methods.items():
        print(f"\n{method_name.upper()}")

        all_results[set_name][method_name] = evaluate(
            search_function,
            queries
        )


# Display a compact comparison table
print("\n" + "=" * 70)
print("FINAL EVALUATION SUMMARY")
print("=" * 70)

for set_name, results in all_results.items():
    print(f"\n{set_name}")

    print(
        f"{'Method':<25}"
        f"{'P@3':>9}"
        f"{'MRR@5':>9}"
        f"{'MAP@5':>9}"
        f"{'Hit@1':>9}"
    )

    print("-" * 61)

    for method, metrics in results.items():
        print(
            f"{method:<25}"
            f"{metrics['P@3']:>9.4f}"
            f"{metrics['MRR@5']:>9.4f}"
            f"{metrics['MAP@5']:>9.4f}"
            f"{metrics['Hit@1']:>9.4f}"
        )