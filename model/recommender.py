from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def experience_weight(exp: str) -> float:
    """
    Assign weight based on experience string
    """
    exp = exp.lower()

    if "0" in exp or "1" in exp:
        return 0.2      # Junior
    elif "2" in exp or "3" in exp:
        return 0.1      # Mid-level
    else:
        return 0.3      # Senior


def recommend(job_text: str, job_experience: str, df, top_n: int = 3):
    """
    Recommend assessments based on job text + experience weighting
    """

    vectorizer = TfidfVectorizer()
    assessment_vectors = vectorizer.fit_transform(df["combined_text"])

    job_vector = vectorizer.transform([job_text])

    similarity_scores = cosine_similarity(job_vector, assessment_vectors).flatten()

    df = df.copy()
    df["score"] = similarity_scores

    # ➕ Add experience-based weight
    weight = experience_weight(job_experience)
    df["final_score"] = df["score"] + weight

    # 🔽 Sort by final_score
    top_results = df.sort_values(
        by="final_score",
        ascending=False
    ).head(top_n)

    return top_results["assessment_name"].tolist()

def core_skill_bonus(job_skills, core_skills_text):
    score = 0
    for skill in job_skills:
        if skill.lower() in core_skills_text.lower():
            score += 0.15   # strong boost
    return score

def confidence(score, max_score):
    if max_score == 0:
        return 0.0
    return round((score / max_score) * 100, 2)