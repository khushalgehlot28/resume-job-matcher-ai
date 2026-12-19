"""Skill extraction against a curated skill vocabulary."""
import re
SKILLS=["python","javascript","typescript","react","node.js","html","css","tailwind","sql","postgresql","mysql","mongodb","git","github","docker","kubernetes","aws","azure","gcp","machine learning","deep learning","nlp","pandas","numpy","scikit-learn","tensorflow","pytorch","fastapi","flask","django","rest api","graphql","java","c++","data analysis","excel","tableau","power bi","figma","ui design","testing","ci/cd","linux","redis","firebase","vue","angular","next.js","express","statistics","a/b testing"]
_ALIASES={"js":"javascript","ts":"typescript","react.js":"react","reactjs":"react","node":"node.js","nodejs":"node.js","ml":"machine learning","sklearn":"scikit-learn","postgres":"postgresql","restful":"rest api","rest":"rest api"}
def extract_skills(text):
    if not isinstance(text,str): raise TypeError("text must be a string")
    low=" "+re.sub(r"[^a-z0-9+#./ ]"," ",text.lower())+" "
    found=set()
    for skill in SKILLS:
        if re.search(r"(?<![a-z0-9])"+re.escape(skill)+r"(?![a-z0-9])",low): found.add(skill)
    for alias,canonical in _ALIASES.items():
        if re.search(r"(?<![a-z0-9.])"+re.escape(alias)+r"(?![a-z0-9])",low): found.add(canonical)
    return sorted(found)
def skill_gap(resume_text,job_text):
    """Skills required by the job but missing from the resume (and the matched ones)."""
    resume,job=set(extract_skills(resume_text)),set(extract_skills(job_text))
    return {"matched":sorted(resume&job),"missing":sorted(job-resume),"resume_skills":sorted(resume),"job_skills":sorted(job)}
