
import json
import re
from pathlib import Path

KB_FILE = Path("knowledge_base.json")

STOPWORDS = {
    "the", "and", "for", "with", "from",
    "this", "that", "user", "unable", "cannot",
    "when", "what", "how", "has", "have"
}


def tokenize(text):

    words = re.findall(r"[a-z0-9]+", text.lower())

    return {
        word for word in words
        if word not in STOPWORDS and len(word) > 1
    }


def search_knowledge_base(description, limit=3):

    with KB_FILE.open("r", encoding="utf-8") as file:
        articles = json.load(file)

    ticket_words = tokenize(description)

    results = []

    for article in articles:

        searchable_text = " ".join([
            article["title"],
            article["category"],
            " ".join(article["keywords"]),
            article["guidance"]
        ])

        article_words = tokenize(searchable_text)

        matched_words = ticket_words.intersection(article_words)

        score = len(matched_words)

        if score > 0:

            results.append({
                "article": article,
                "score": score,
                "matched_words": sorted(matched_words)
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:limit]


if __name__ == "__main__":

    ticket = "SAML login fails because of certificate signature validation"

    matches = search_knowledge_base(ticket)

    print("\nKNOWLEDGE BASE SEARCH")

    for result in matches:

        article = result["article"]

        print("\nArticle:", article["id"])
        print("Title:", article["title"])
        print("Match score:", result["score"])
        print("Matched terms:", result["matched_words"])
        print("Guidance:", article["guidance"])
