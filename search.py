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
    "enough", "don", "not", "much",
    "some", "any", "know", "going", "at",
    "if", "be", "been", "but", "so",
    "we", "our", "you", "your", "they",
    "their", "other", "also", "just",
    "will", "when", "which", "someone",
    "something", "please", "than", "up"
}

# Tokenize text and remove stop words
def tokenize(text):
    words = re.findall(r"\b\w+\b", text.lower())
    return [word for word in words if word not in stop_words]

# Combine searchable fields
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
    "failing": ["grades", "academic", "advising"],
    "failed": ["grades", "academic", "advising"],
    "fail": ["grades", "academic", "advising"],
    "struggling": ["academic", "support", "tutoring"],
    "gpa": ["grades", "academic", "advising"],
    "probation": ["academic", "standing", "advising"],
    "major": ["academic", "advising", "exploration"],
    "transfer": ["academic", "advising", "major"],
    "switch": ["change", "major", "advising"],
    "dropping": ["withdrawal", "advising"],
    "drop": ["withdrawal", "advising"],
    "withdraw": ["withdrawal", "advising"],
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
    "scholorship": ["scholarships", "financial", "aid"],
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

    # Campus life
    "dinning": ["dining"],
    "swipes": ["meal", "dining"],
    "dorm": ["housing", "residence", "hall"],
    "roommates": ["roommate", "housing"],
    "freshman": ["incoming", "orientation"],
    "freshmen": ["incoming", "orientation"],
    "packing": ["checklist", "move"],
    "lockout": ["housing", "keys"],
    "icard": ["identification", "card"],
    "bus": ["mtd", "transportation"],
    "buses": ["mtd", "transportation"],
    "gym": ["recreation", "fitness"],
    "parking": ["visitors", "permit"],

    # Student involvement
    "sororities": ["sorority", "recruitment"],
    "fraternities": ["fraternity", "recruitment"],
    "frat": ["fraternity", "recruitment"],
    "frats": ["fraternity", "recruitment"],
    "rushing": ["recruitment", "greek"],
    "pledging": ["recruitment", "greek"],
    "rso": ["organizations", "clubs"],
    "clubs": ["organizations", "involvement"],

    # Cultural and community resources
    "lgbtq": ["gender", "sexuality", "queer"],
    "lgbt": ["gender", "sexuality", "queer"],
    "queer": ["gender", "sexuality", "lgbtq"],
    "transgender": ["gender", "sexuality"],
    "nonbinary": ["gender", "sexuality"],
    "hispanic": ["latino", "latina"],
    "indigenous": ["native", "american"],
    "veterans": ["veteran", "military"],
    "religious": ["faith", "organizations"],
    "spiritual": ["faith", "organizations"],

    # Technology and health
    "computer": ["laptop", "technology"],
    "broken": ["repair"],
    "iolab": ["equipment", "checkout"],
    "printing": ["print", "library"],
    "software": ["webstore", "license"],
    "sick": ["health", "medical"],
    "ill": ["health", "medical"],
    "medication": ["health", "medical"],
    "accommodation": ["accommodations", "accessibility"]
}

# Phrases that provide additional context
related_phrases = {
    # Academic support and policies
    "linear algebra": ["linear", "algebra", "math", "tutoring"],
    "dropping a class": ["drop", "withdrawal", "advising", "registrar"],
    "drop a class": ["drop", "withdrawal", "advising", "registrar"],
    "drop a course": ["drop", "withdrawal", "advising", "registrar"],
    "academic probation": ["probation", "standing", "policy", "advising"],
    "low gpa": ["gpa", "standing", "probation", "advising"],
    "gpa is too low": ["gpa", "standing", "probation", "advising"],
    "fail a class": ["failed", "grade", "replacement", "policy", "advising"],
    "failed a class": ["failed", "grade", "replacement", "policy", "advising"],
    "failing a class": ["grades", "tutoring", "advising"],
    "retake a class": ["grade", "replacement", "registrar", "policy"],
    "registration hold": ["registration", "hold", "registrar"],
    "pick a major": ["major", "exploration", "advising"],
    "choose a major": ["major", "exploration", "advising"],
    "change my major": ["major", "transfer", "advising"],
    "switch majors": ["major", "transfer", "advising"],
    "switch out of": ["major", "transfer", "advising"],
    "transfer into engineering": ["engineering", "transfer", "major", "advising"],

    # Mental health and community
    "impostor syndrome": ["impostor", "syndrome", "belonging", "counseling"],
    "imposter syndrome": ["imposter", "syndrome", "belonging", "counseling"],
    "don't belong": ["belonging", "community", "counseling"],
    "do not belong": ["belonging", "community", "counseling"],
    "fit in": ["belonging", "community"],
    "make friends": ["belonging", "friends", "involvement"],
    "mental health": ["counseling", "therapy"],
    "first generation": ["first", "generation", "community"],
    "first gen": ["first", "generation", "community"],
    "lgbtq friendly": ["lgbtq", "gender", "sexuality", "queer"],
    "cultural houses": ["cultural", "centers", "community"],
    "without joining greek life": ["belonging", "clubs", "organizations", "involvement"],

    # Financial and basic needs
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

    # New student and campus life
    "dining dollars": ["dining", "dollars", "meal", "swipes"],
    "dinning dollars": ["dining", "dollars", "meal", "swipes"],
    "meal plan": ["meal", "plan", "dining"],
    "meal swipes": ["meal", "swipes", "dining"],
    "green street": ["dining", "dollars", "restaurants"],
    "move in": ["move", "packing", "checklist", "housing"],
    "welcome week": ["welcome", "week", "orientation", "events"],
    "winter break": ["winter", "break", "housing", "residence"],
    "thanksgiving break": ["thanksgiving", "housing", "break"],
    "student id": ["identification", "card", "icard"],
    "lost my id": ["lost", "replacement", "icard"],
    "campus bus": ["mtd", "transportation", "fare"],
    "bus fare": ["mtd", "transportation", "fare"],
    "late at night": ["safety", "safewalk", "saferide"],
    "join a sorority": ["sorority", "recruitment", "greek"],
    "join a fraternity": ["fraternity", "recruitment", "greek"],
    "student organizations": ["organizations", "clubs", "involvement"],
    "campus job": ["student", "employment", "work", "study"],

    # Libraries and technology
    "study at grainger": ["grainger", "library", "study", "spaces"],
    "study room": ["library", "study", "room", "reserve"],
    "rent an iolab": ["iolab", "equipment", "checkout"],
    "borrow an iolab": ["iolab", "equipment", "checkout"],
    "free software": ["software", "webstore", "license"],
    "laptop broke": ["laptop", "technology", "loaner"],
    "broken laptop": ["laptop", "technology", "loaner"],
    "borrow a laptop": ["laptop", "technology", "loaner"],
    "office hours": ["academic", "tutoring"],
    "study abroad": ["international", "exchange"]
}

# Expand queries using phrase context and related words
def expand_query(query):
    normalized_query = query.lower().replace("’", "'")
    normalized_query = re.sub(r"[-–—]", " ", normalized_query)
    normalized_query = re.sub(r"\s+", " ", normalized_query)

    phrase_terms = []
    remaining_query = normalized_query

    # Match longer phrases first
    phrases = sorted(related_phrases, key=len, reverse=True)

    for phrase in phrases:
        pattern = r"\b" + re.escape(phrase) + r"\b"

        if re.search(pattern, remaining_query):
            phrase_terms.extend(related_phrases[phrase])

            # Remove matched phrases to avoid conflicting expansions
            remaining_query = re.sub(pattern, " ", remaining_query)

    # Avoid confusing computer science with computer equipment
    remaining_query = remaining_query.replace(
        "computer science", "academic"
    )

    # Preserve meaningful words outside matched phrases
    words = tokenize(remaining_query)
    expanded = words + phrase_terms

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

    # Handle empty searches
    if not tokens:
        results = data.iloc[0:0].copy()
        results["score"] = pd.Series(dtype=float)
        return results

    # Calculate BM25 relevance scores
    scores = bm25.get_scores(tokens)

    # Store scores alongside each resource
    results = data.copy()
    results["score"] = scores

    # Remove results with nonpositive scores
    results = results[results["score"] > 0]

    # Sort from highest to lowest relevance
    results = results.sort_values("score", ascending=False)

    # Filter weak matches relative to the highest score
    if expand and not results.empty:
        minimum_score = results["score"].max() * 0.40
        results = results[results["score"] >= minimum_score]

    # Return the top matching resources
    return results.head(top_k)

# Test the search engine through the terminal
if __name__ == "__main__":
    query = input("Enter your search: ")
    results = search_resources(query)
    print(results[["title", "score"]].to_string(index=False))