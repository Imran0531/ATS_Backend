# from sentence_transformers import util

# def normalize_semantic(sem):
#     """
#     Convert semantic similarity from [-1, 1] to [0, 1]
#     """
#     return (sem + 1.0) / 2.0

# def compute_combined_score(semantic, skill_cov, experience, weights=(0.5, 0.3, 0.2)):
#     """
#     Compute final ATS score as weighted combination
#     """
#     sem_n = normalize_semantic(semantic)
#     w_sem, w_skill, w_exp = weights
#     raw = w_sem * sem_n + w_skill * skill_cov + w_exp * experience
#     return round(raw * 100.0, 2)

# def top_matching_sentences(jd_text, resume_text, model, top_k=5):
#     """
#     Returns top_k most similar sentence pairs between job description and resume
#     """
#     jd_sentences = [s.strip() for s in jd_text.split(".") if s.strip()]
#     res_sentences = [s.strip() for s in resume_text.split(".") if s.strip()]
#     if not jd_sentences or not res_sentences:
#         return []

#     # Encode sentences
#     emb_jd = model.encode(jd_sentences, convert_to_tensor=True)
#     emb_res = model.encode(res_sentences, convert_to_tensor=True)

#     # Compute cosine similarity
#     cos_scores = util.cos_sim(emb_jd, emb_res)

#     pairs = []
#     for i in range(cos_scores.shape[0]):
#         row = cos_scores[i]
#         topk = min(top_k, row.shape[0])
#         top_idxs = row.topk(k=topk).indices.tolist()
#         for idx in top_idxs:
#             pairs.append({
#                 "jd_sentence": jd_sentences[i],
#                 "resume_sentence": res_sentences[idx],
#                 "score": float(cos_scores[i, idx])
#             })

#     # Sort by score descending
#     pairs_sorted = sorted(pairs, key=lambda x: x["score"], reverse=True)
#     return pairs_sorted[:top_k]
# from sentence_transformers import util
# import re

# def normalize_semantic(sem):
#     """
#     Convert semantic similarity from [-1, 1] to [0, 1]
#     """
#     return max((sem + 1.0) / 2.0, 0.0)  # ensure non-negative

# def calculate_experience_fit(resume_text, required_years=2):
#     """
#     Checks if resume mentions enough years of experience.
#     Returns 0..1 score.
#     """
#     matches = re.findall(r'(\d+)\s*(?:year|yrs|years)', resume_text.lower())
#     if not matches:
#         return 0.0
#     max_years = max(int(m) for m in matches)
#     return min(max_years / required_years, 1.0)

# def compute_combined_score(semantic, skill_cov, experience, weights=(0.5, 0.3, 0.2)):
#     """
#     Compute final ATS score as weighted combination
#     """
#     sem_n = normalize_semantic(semantic)

#     # Penalize completely irrelevant resumes
#     if sem_n < 0.1 and skill_cov == 0:
#         return 1.0  # almost zero

#     # Adjust weights dynamically if experience=0
#     w_sem, w_skill, w_exp = weights
#     if experience == 0:
#         w_exp = 0
#         total_w = w_sem + w_skill
#         w_sem /= total_w
#         w_skill /= total_w

#     raw = w_sem * sem_n + w_skill * skill_cov + w_exp * experience
#     return round(raw * 100.0, 2)

# def top_matching_sentences(jd_text, resume_text, model, top_k=5):
#     """
#     Returns top_k most similar sentence pairs between job description and resume
#     """
#     jd_sentences = [s.strip() for s in jd_text.split(".") if s.strip()]
#     res_sentences = [s.strip() for s in resume_text.split(".") if s.strip()]
#     if not jd_sentences or not res_sentences:
#         return []

#     # Encode sentences
#     emb_jd = model.encode(jd_sentences, convert_to_tensor=True)
#     emb_res = model.encode(res_sentences, convert_to_tensor=True)

#     # Compute cosine similarity
#     cos_scores = util.cos_sim(emb_jd, emb_res)

#     pairs = []
#     for i in range(cos_scores.shape[0]):
#         row = cos_scores[i]
#         topk = min(top_k, row.shape[0])
#         top_idxs = row.topk(k=topk).indices.tolist()
#         for idx in top_idxs:
#             pairs.append({
#                 "jd_sentence": jd_sentences[i],
#                 "resume_sentence": res_sentences[idx],
#                 "score": float(cos_scores[i, idx])
#             })

#     # Sort by score descending
#     pairs_sorted = sorted(pairs, key=lambda x: x["score"], reverse=True)
#     return pairs_sorted[:top_k]


# from here new code starts

# from sentence_transformers import util
# import re

# # Minimum thresholds
# SEMANTIC_THRESHOLD = 0.25   # Below this, consider semantic irrelevant
# TOP_MATCH_THRESHOLD = 0.2   # Minimum score to show in top matches

# def normalize_semantic(sem):
#     """
#     Convert semantic similarity from [-1, 1] to [0, 1].
#     Ensures no negative scores.
#     """
#     return max((sem + 1.0) / 2.0, 0.0)


# def calculate_experience_fit(resume_text, required_years=2):
#     """
#     Estimate experience fit by detecting years of experience from resume text.
#     Returns a normalized score between 0 and 1.
#     """
#     matches = re.findall(r'(\d+)\s*(?:year|yrs|years)', resume_text.lower())
#     if not matches:
#         return 0.0
#     max_years = max(int(m) for m in matches)
#     return min(max_years / required_years, 1.0)


# def compute_combined_score(semantic, skill_cov, experience, weights=(0.5, 0.3, 0.2)):
#     """
#     Compute final ATS score as a weighted combination of:
#     - Semantic similarity
#     - Skill coverage
#     - Experience fit

#     Ensures that completely irrelevant resumes get 0%.
#     """
#     sem_n = normalize_semantic(semantic)

#     # Force 0 if semantic similarity and skill coverage are too low
#     if sem_n < SEMANTIC_THRESHOLD and skill_cov < 0.1:
#         return 0.0

#     # Adjust weights dynamically if no experience detected
#     w_sem, w_skill, w_exp = weights
#     if experience == 0:
#         w_exp = 0
#         total_w = w_sem + w_skill
#         w_sem /= total_w
#         w_skill /= total_w

#     raw = w_sem * sem_n + w_skill * skill_cov + w_exp * experience
#     return round(raw * 100.0, 2)


# def top_matching_sentences(jd_text, resume_text, model, top_k=5):
#     """
#     Returns top_k most similar sentence pairs between job description and resume.
#     Only includes sentences above TOP_MATCH_THRESHOLD.
#     """
#     jd_sentences = [s.strip() for s in jd_text.split(".") if s.strip()]
#     res_sentences = [s.strip() for s in resume_text.split(".") if s.strip()]
#     if not jd_sentences or not res_sentences:
#         return []

#     # Encode sentences
#     emb_jd = model.encode(jd_sentences, convert_to_tensor=True)
#     emb_res = model.encode(res_sentences, convert_to_tensor=True)

#     # Cosine similarity
#     cos_scores = util.cos_sim(emb_jd, emb_res)

#     pairs = []
#     for i in range(cos_scores.shape[0]):
#         row = cos_scores[i]
#         for idx, score in enumerate(row):
#             if score.item() >= TOP_MATCH_THRESHOLD:
#                 pairs.append({
#                     "jd_sentence": jd_sentences[i],
#                     "resume_sentence": res_sentences[idx],
#                     "score": float(score)
#                 })

#     # Sort by score descending and return top_k
#     pairs_sorted = sorted(pairs, key=lambda x: x["score"], reverse=True)
#     return pairs_sorted[:top_k]

# from sentence_transformers import util
# import re

# # Thresholds
# SEMANTIC_THRESHOLD = 0.25   # Below this, semantic is considered irrelevant
# SKILL_THRESHOLD = 0.1       # Below this, skills considered unmatched
# TOP_MATCH_THRESHOLD = 0.2   # Minimum similarity to show in top matches

# def normalize_semantic(sem):
#     """
#     Convert semantic similarity from [-1, 1] to [0, 1]
#     Ensures no negative scores.
#     """
#     return max((sem + 1.0) / 2.0, 0.0)


# def calculate_experience_fit(resume_text, required_years=2):
#     """
#     Estimate experience fit by detecting years of experience from resume text.
#     Returns normalized score 0..1
#     """
#     matches = re.findall(r'(\d+)\s*(?:year|yrs|years)', resume_text.lower())
#     if not matches:
#         return 0.0
#     max_years = max(int(m) for m in matches)
#     return min(max_years / required_years, 1.0)


# def compute_combined_score(semantic, skill_cov, experience, weights=(0.5, 0.3, 0.2)):
#     """
#     Compute final ATS score as weighted combination of:
#     - Semantic similarity
#     - Skill coverage
#     - Experience fit

#     Forces 0% if completely irrelevant
#     """
#     sem_n = normalize_semantic(semantic)

#     # Force 0 if completely irrelevant
#     if sem_n < SEMANTIC_THRESHOLD and skill_cov < SKILL_THRESHOLD and experience == 0:
#         return 0.0

#     # Adjust weights dynamically if no experience
#     w_sem, w_skill, w_exp = weights
#     if experience == 0:
#         w_exp = 0
#         total_w = w_sem + w_skill
#         w_sem /= total_w
#         w_skill /= total_w

#     raw = w_sem * sem_n + w_skill * skill_cov + w_exp * experience
#     return round(raw * 100.0, 2)


# def top_matching_sentences(jd_text, resume_text, model, top_k=5):
#     """
#     Returns top_k most similar sentence pairs between JD and resume.
#     Only includes matches above TOP_MATCH_THRESHOLD.
#     """
#     jd_sentences = [s.strip() for s in jd_text.split(".") if s.strip()]
#     res_sentences = [s.strip() for s in resume_text.split(".") if s.strip()]
#     if not jd_sentences or not res_sentences:
#         return []

#     # Encode sentences
#     emb_jd = model.encode(jd_sentences, convert_to_tensor=True)
#     emb_res = model.encode(res_sentences, convert_to_tensor=True)

#     # Compute cosine similarity
#     cos_scores = util.cos_sim(emb_jd, emb_res)

#     pairs = []
#     for i in range(cos_scores.shape[0]):
#         row = cos_scores[i]
#         for idx, score in enumerate(row):
#             if score.item() >= TOP_MATCH_THRESHOLD:
#                 pairs.append({
#                     "jd_sentence": jd_sentences[i],
#                     "resume_sentence": res_sentences[idx],
#                     "score": float(score)
#                 })

#     # Sort by score descending and return top_k
#     pairs_sorted = sorted(pairs, key=lambda x: x["score"], reverse=True)
#     return pairs_sorted[:top_k]



from sentence_transformers import util
import re

# Minimum thresholds
SEMANTIC_THRESHOLD = 0.25   # below this, consider semantic irrelevant
TOP_MATCH_THRESHOLD = 0.2   # minimum score to show in top matches

def normalize_semantic(sem):
    """
    Convert semantic similarity from [-1, 1] to [0, 1].
    Returns 0 if semantic similarity is below threshold.
    """
    if sem < SEMANTIC_THRESHOLD:
        return 0.0
    return min(max((sem + 1.0) / 2.0, 0.0), 1.0)


def calculate_experience_fit(resume_text, required_years=2):
    """
    Estimate experience fit by detecting years of experience from resume text.
    Returns a normalized score between 0 and 1.
    """
    matches = re.findall(r'(\d+)\s*(?:year|yrs|years)', resume_text.lower())
    if not matches:
        return 0.0
    max_years = max(int(m) for m in matches)
    return min(max_years / required_years, 1.0)


def compute_combined_score(semantic, skill_cov, experience, weights=(0.5, 0.3, 0.2)):
    """
    Compute final ATS score as a weighted combination of:
    - Semantic similarity
    - Skill coverage
    - Experience fit

    Ensures that completely irrelevant resumes get 0%.
    """
    # Apply threshold for irrelevant semantic
    if semantic < SEMANTIC_THRESHOLD and skill_cov < 0.1:
        return 0.0

    sem_n = normalize_semantic(semantic)

    # Adjust weights dynamically if no experience detected
    w_sem, w_skill, w_exp = weights
    if experience == 0:
        w_exp = 0
        total_w = w_sem + w_skill
        w_sem /= total_w
        w_skill /= total_w

    raw = w_sem * sem_n + w_skill * skill_cov + w_exp * experience
    return round(raw * 100.0, 2)


def top_matching_sentences(jd_text, resume_text, model, top_k=5):
    """
    Returns top_k most similar sentence pairs between job description and resume.
    Only includes sentences above TOP_MATCH_THRESHOLD.
    """
    jd_sentences = [s.strip() for s in jd_text.split(".") if s.strip()]
    res_sentences = [s.strip() for s in resume_text.split(".") if s.strip()]
    if not jd_sentences or not res_sentences:
        return []

    # Encode sentences
    emb_jd = model.encode(jd_sentences, convert_to_tensor=True)
    emb_res = model.encode(res_sentences, convert_to_tensor=True)

    # Cosine similarity
    cos_scores = util.cos_sim(emb_jd, emb_res)

    pairs = []
    for i in range(cos_scores.shape[0]):
        row = cos_scores[i]
        for idx, score in enumerate(row):
            if score.item() >= TOP_MATCH_THRESHOLD:
                pairs.append({
                    "jd_sentence": jd_sentences[i],
                    "resume_sentence": res_sentences[idx],
                    "score": float(score)
                })

    # Sort by score descending and return top_k
    pairs_sorted = sorted(pairs, key=lambda x: x["score"], reverse=True)
    return pairs_sorted[:top_k]
