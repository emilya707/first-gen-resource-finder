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
    "finding", "want", "can", "how", "where",
    "m", "s", "t", "ve", "re", "have", "has",
    "do", "does", "what", "should", "would",
    "could", "get", "into", "about"
}

# Tokenize text and remove stop words
def tokenize(text):
    words = re.findall(r"\b\w+\b", text.lower())
    return [word for word in words if word not in stop_words]

# Combine the searchable fields
documents = (
    data["title"] + " " +
    data["category"] + " " +
    data["description"] + " " +
    data["keywords"]
)

# Create the BM25 index
tokenized_docs = [tokenize(doc) for doc in documents]
bm25 = BM25Okapi(tokenized_docs)

# Related terms for common student searches
related_terms = {
    # Academic support
    "calculus": ["math", "tutoring"],
    "algebra": ["math", "tutoring"],
    "statistics": ["math", "tutoring"],
    "physics": ["science", "tutoring"],
    "failing": ["grades", "academic", "advising", "tutoring"],
    "failed": ["grades", "academic", "advising", "tutoring"],
    "struggling": ["academic", "support", "tutoring"],
    "gpa": ["grades", "academic", "advising"],
    "probation": ["academic", "advising", "grades"],
    "major": ["academic", "advising", "exploration"],
    "transfer": ["academic", "advising", "major"],
    "exam": ["studying", "tutoring"],
    "midterm": ["exam", "studying", "tutoring"],
    "essay": ["writing", "paper"],

    # Career preparation
    "internship": ["career", "employment"],
    "internships": ["internship", "career"],
    "job": ["career", "employment"],
    "jobs": ["career", "employment"],
    "interviews": ["interview", "career"],
    "networking": ["career", "mentor", "professional"],

    # Financial assistance
    "tuition": ["financial", "aid", "scholarships"],
    "money": ["financial", "aid", "expenses"],
    "scholarship": ["scholarships", "financial", "aid"],
    "broke": ["financial", "expenses"],
    "debt": ["financial", "loans"],
    "fafsa": ["financial", "aid", "grants"],
    "textbooks": ["books", "materials"],

    # Food and basic needs
    "groceries": ["food", "pantry"],
    "hungry": ["food", "meals"],
    "hunger": ["food", "pantry"],
    "eat": ["food", "meals"],
    "homeless": ["housing", "basic", "needs"],
    "apartment": ["housing", "lease"],
    "eviction": ["housing", "rent", "legal"],

    # Mental health and belonging
    "stressed": ["stress", "anxiety", "counseling"],
    "anxious": ["anxiety", "counseling"],
    "depressed": ["depression", "counseling"],
    "lonely": ["loneliness", "community", "belonging"],
    "impostor": ["belonging", "counseling"],
    "imposter": ["belonging", "counseling"],
    "burnout": ["stress", "counseling"],
    "homesick": ["community", "belonging", "counseling"],
    "friends": ["community", "belonging"],

    # Technology and health
    "computer": ["laptop", "technology"],
    "broken": ["repair"],
    "sick": ["health", "medical"],
    "ill": ["health", "medical"],
    "medication": ["health", "medical"],
    "accommodation": ["accommodations", "accessibility"]
}

# Recognize common phrases used by students
related_phrases = {
    "linear algebra": ["math", "tutoring"],
    "impostor syndrome": ["belonging", "counseling"],
    "imposter syndrome": ["belonging", "counseling"],
    "pick a major": ["academic", "advising", "exploration"],
    "choose a major": ["academic", "advising", "exploration"],
    "change my major": ["academic", "advising", "transfer"],
    "transfer into engineering": ["transfer", "advising", "major"],
    "academic probation": ["grades", "advising", "academic"],
    "first generation": ["first", "gen", "community", "belonging"],
    "first gen": ["first", "generation", "community"],
    "food insecurity": ["food", "pantry", "meals"],
    "can't afford food": ["food", "pantry", "meals"],
    "can't afford groceries": ["food", "pantry", "meals"],
    "can't afford college": ["financial", "aid", "tuition"],
    "paying for college": ["financial", "aid", "tuition"],
    "mental health": ["counseling", "therapy"],
    "laptop broke": ["laptop", "technology", "loaner"],
    "office hours": ["academic", "tutoring"],
    "study abroad": ["international", "exchange"]
}

# Expand the query with related words and phrases
def expand_query(query):
    words = tokenize(query)
    expanded = words.copy()

    normalized_query = query.lower().replace("’", "'")

    for phrase, terms in related_phrases.items():
        if phrase in normalized_query:
            expanded.extend(terms)

    for word in words:
        if word in related_terms:
            expanded.extend(related_terms[word])

    return list(dict.fromkeys(expanded))

# Search and rank resources
def search_resources(query, top_k=5, expand=True):

    # Choose whether to use query expansion
    if expand:
        tokens = expand_query(query)
    else:
        tokens = tokenize(query)

    # Calculate BM25 relevance scores
    scores = bm25.get_scores(tokens)

    # Store scores alongside each resource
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