# import os
# import spacy
# from spacy.matcher import PhraseMatcher

# # load once (ensure en_core_web_sm installed)
# nlp = spacy.load("en_core_web_sm")

# def load_canonical_skills(path):
#     if not path or not os.path.exists(path):
#         return []
#     with open(path, "r", encoding="utf-8") as f:
#         skills = [l.strip().lower() for l in f if l.strip()]
#     return skills

# def build_skill_matcher(skills):
#     matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
#     patterns = [nlp.make_doc(s) for s in skills]
#     matcher.add("SKILLS", patterns)
#     return matcher

# def extract_skills_from_text(text, skills):
#     if not skills:
#         return set()
#     matcher = build_skill_matcher(skills)
#     doc = nlp(text)
#     found = set()
#     for _, start, end in matcher(doc):
#         found.add(doc[start:end].text.lower())
#     return found

import os
import spacy
from spacy.matcher import PhraseMatcher

# Load spaCy model once
nlp = spacy.load("en_core_web_sm")

def load_canonical_skills(path):
    """
    Load a list of canonical skills from a text file.
    Each line should contain one skill.
    """
    if not path or not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        skills = [line.strip().lower() for line in f if line.strip()]
    return skills

def build_skill_matcher(skills):
    """
    Create a PhraseMatcher for the given skills list.
    """
    matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
    patterns = [nlp.make_doc(skill) for skill in skills]
    matcher.add("SKILLS", patterns)
    return matcher

def extract_skills_from_text(text, skills):
    """
    Extract skills from the text using PhraseMatcher.
    Returns a set of found skills in lowercase.
    """
    if not skills or not text:
        return set()
    
    matcher = build_skill_matcher(skills)
    doc = nlp(text)
    matches = matcher(doc)
    found = {doc[start:end].text.lower() for _, start, end in matches}
    return found
