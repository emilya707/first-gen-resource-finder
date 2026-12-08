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
    "could", "get", "into", "about", "out",
    "too", "very", "really", "here", "there",
    "like", "feel", "thinking", "happens",
    "enough", "don", "not", "low", "much",
    "some", "any", "know", "going", "at",
    "if", "be", "been", "but", "so"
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
    "physics": ["math", "tutoring"],
    "failing": ["grades", "academic", "advising", "tutoring"],
    "failed": ["grades", "academic", "advising", "tutoring"],
    "struggling": ["academic", "support", "tutoring"],
    "gpa": ["grades", "academic", "advising"],
    "probation": ["academic", "advising", "grades"],
    "major": ["academic", "advising", "exploration"],
    "transfer": ["academic", "advising", "major"],
    "switch": ["change", "major", "advising"],
    "dropping": ["academic", "advising", "classes"],
    "drop": ["academic", "advising", "classes"],
    "withdraw": ["academic", "advising"],
    "class": ["classes", "academic"],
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
    "eat": ["food", "meals", "pantry"],
    "homeless": ["housing", "basic", "needs"],
    "apartment": ["housing", "lease"],
    "eviction": ["housing", "rent", "legal"],

    # Mental health and belonging
    "stressed": ["stress", "anxiety", "counseling"],
    "anxious": ["anxiety", "counseling"],
    "depressed": ["depression", "counseling"],
    "lonely": ["loneliness", "community", "belonging"],
    "belong": ["belonging", "community"],
    "isolated": ["loneliness", "community", "counseling"],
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

# Phrases that provide more context than individual words
related_phrases = {
    "linear algebra": ["math", "tutoring"],
    "dropping a class": ["academic", "advising", "classes"],
    "drop a class": ["academic", "advising", "classes"],
    "drop a course": ["academic", "advising", "classes"],
    "academic probation": ["grades", "advising", "academic"],
    "low gpa": ["grades", "academic", "advising"],
    "gpa is too low": ["grades", "academic", "advising"],
    "failing a class": ["grades", "tutoring", "advising"],

    "pick a major": ["major", "exploration", "advising"],
    "choose a major": ["major", "exploration", "advising"],
    "change my major": ["major", "transfer", "advising"],
    "switch majors": ["major", "transfer", "advising"],
    "switch out of": ["major", "transfer", "advising"],
    "transfer into engineering": ["engineering", "transfer", "major", "advising"],

    "impostor syndrome": ["belonging", "community", "counseling"],
    "imposter syndrome": ["belonging", "community", "counseling"],
    "don't belong": ["belonging", "community", "counseling"],
    "do not belong": ["belonging", "community", "counseling"],
    "fit in": ["belonging", "community"],
    "make friends": ["community", "belonging"],
    "mental health": ["counseling", "therapy"],
    "first generation": ["first", "generation", "community"],
    "first gen": ["first", "generation", "community"],

    "food insecurity": ["food", "pantry", "meals"],
    "can't afford food": ["food", "pantry", "meals"],
    "can't afford groceries": ["food", "pantry", "meals"],
    "money to eat": ["food", "pantry", "meals"],
    "afford to eat": ["food", "pantry", "meals"],
    "free food": ["food", "pantry", "meals"],

    "can't afford college": ["financial", "aid", "tuition"],
    "paying for college": ["financial", "aid", "tuition"],
    "pay for college": ["financial", "aid", "tuition"],
    "pay my rent": ["housing", "rent", "emergency"],

    "laptop broke": ["laptop", "technology", "loaner"],
    "broken laptop": ["laptop", "technology", "loaner"],
    "borrow a laptop": ["laptop", "technology", "loaner"],
    "office hours": ["academic", "tutoring"],
    "study abroad": ["international", "exchange"]
}

# Expand queries while prioritizing phrase context
def expand_query(query):
    normalized_query = query.lower().replace("’", "'")
    normalized_query = re.sub(r"\s+", " ", normalized_query)

    phrase_terms = []

    # Check phrases before expanding individual words
    for phrase, terms in related_phrases.items():
        pattern = r"\b" + re.escape(phrase) + r"\b"

        if re.search(pattern, normalized_query):
            phrase_terms.extend(terms)

    # Use phrase context when a known phrase is found
    if phrase_terms:
        return list(dict.fromkeys(phrase_terms))

    # Avoid confusing computer science with computer equipment
    normalized_query = normalized_query.replace(
        "computer science", "academic"
    )

    # Expand individual words when no phrase matches
    words = tokenize(normalized_query)
    expanded = words.copy()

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