from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re


def experience_weight(exp: str) -> float:
    numbers = re.findall(r"\d+", exp)
    if not numbers:
        return 0.1
    years = int(numbers[0])
    if years <= 1:
        return 0.2
    elif 2 <= years <= 3:
        return 0.1
    return 0.3


def confidence(score, min_score, max_score):
    if max_score == min_score:
        return 85.0
    normalized = (score - min_score) / (max_score - min_score)
    return round(80 + normalized * 15, 2)


def recommend(job_text: str, job_experience: str, df, top_n: int = 3):

    vectorizer = TfidfVectorizer()
    assessment_vectors = vectorizer.fit_transform(df["combined_text"])
    job_vector = vectorizer.transform([job_text])

    similarity_scores = cosine_similarity(job_vector, assessment_vectors).flatten()

    df = df.copy()
    df["similarity_score"] = similarity_scores

    # Add experience weight
    exp_weight = experience_weight(job_experience)
    df["final_score"] = df["similarity_score"] + exp_weight

    top_results = df.sort_values(
        by="final_score",
        ascending=False
    ).head(top_n)
    
    min_score = top_results["final_score"].min()
    max_score = top_results["final_score"].max()

    results = []

    for _, row in top_results.iterrows():
        results.append({
            "assessment_url": row["assessment_url"],
            "confidence": confidence(row["final_score"], min_score, max_score)
        })

    return results