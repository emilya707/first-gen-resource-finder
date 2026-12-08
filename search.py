import pandas as pd
import re
from pathlib import Path
from rank_bm25 import BM25Okapi

# Load the resource dataset
data = pd.read_csv(Path(__file__).parent / "resources.csv")

# Common words that add little meaning to a search
stop_words = {
    "i", "me", "my", "a", "an", "the", "is", "am",
    "are", "to", "for", "of", "in", "on", "and",
    "with", "it", "that", "this", "need", "help",
    "finding", "want", "can", "how", "where"
}

# Tokenize text and remove stop words
def tokenize(text):
    words = re.findall(r"\b\w+\b", text.lower())
    return [word for word in words if word not in stop_words]
# Combine the fields we want to search through
documents = (
    data["title"] + " " +
    data["category"] + " " +
    data["description"] + " " +
    data["keywords"]
)

# Tokenize each document and create the BM25 index
tokenized_docs = [tokenize(doc) for doc in documents]
bm25 = BM25Okapi(tokenized_docs)
# Related terms for common student searches
related_terms = {
    "internship": ["career", "employment"],
    "internships": ["internship", "career"],
    "groceries": ["food", "pantry"],
    "hungry": ["food", "meals"],
    "calculus": ["math", "tutoring"],
    "tuition": ["financial", "aid", "scholarships"],
    "stressed": ["stress", "anxiety", "counseling"],
    "textbooks": ["books", "materials"],
    "computer": ["laptop", "technology"],
    "apartment": ["housing", "lease"],
    "sick": ["health", "medical"],
    "essay": ["writing", "paper"]
}

# Expand the query with related search terms
def expand_query(query):
    words = tokenize(query)
    expanded = words.copy()

    for word in words:
        if word in related_terms:
            expanded.extend(related_terms[word])

    return list(dict.fromkeys(expanded))

def search_resources(query, top_k=5, expand=True):
    # Choose whether to use query expansion
    if expand:
        tokens = expand_query(query)
    else:
        tokens = tokenize(query)

    # Calculate BM25 relevance scores
    scores = bm25.get_scores(tokens)

    # Store the scores alongside each resource
    results = data.copy()
    results["score"] = scores

    # Remove results with nonpositive scores
    results = results[results["score"] > 0]

    # Sort from highest to lowest relevance
    results = results.sort_values("score", ascending=False)

    # Return the top matching resources
    return results.head(top_k)

# Test the search engine through the terminal
if __name__ == "__main__":
    query = input("Enter your search: ")
    results = search_resources(query)
    print(results[["title", "score"]].to_string(index=False))
