"""High-level matching: score one resume against many jobs and rank them."""
from dataclasses import dataclass,field
from .tfidf import TfidfVectorizer,cosine_similarity
from .skills import skill_gap
@dataclass
class MatchResult:
    job_id:str; title:str; score:float; matched_skills:list=field(default_factory=list); missing_skills:list=field(default_factory=list)
    @property
    def score_percent(self): return round(self.score*100,1)
    def to_dict(self): return {"job_id":self.job_id,"title":self.title,"score":round(self.score,4),"score_percent":self.score_percent,"matched_skills":self.matched_skills,"missing_skills":self.missing_skills}
def _validate(resume,jobs):
    if not isinstance(resume,str) or not resume.strip(): raise ValueError("resume text must be a non-empty string")
    if not jobs: raise ValueError("at least one job is required")
    for j in jobs:
        if not isinstance(j,dict) or not str(j.get("description","")).strip(): raise ValueError("each job needs a non-empty 'description'")
def rank_jobs(resume_text,jobs):
    """jobs: list of dicts with id/title/description. Returns MatchResults, best first."""
    _validate(resume_text,jobs)
    vectorizer=TfidfVectorizer()
    vectors=vectorizer.fit_transform([resume_text]+[j["description"] for j in jobs])
    results=[]
    for job,vec in zip(jobs,vectors[1:]):
        gap=skill_gap(resume_text,job["description"])
        results.append(MatchResult(str(job.get("id","")),str(job.get("title","Untitled")),cosine_similarity(vectors[0],vec),gap["matched"],gap["missing"]))
    return sorted(results,key=lambda r:r.score,reverse=True)
def match_score(resume_text,job_text):
    return rank_jobs(resume_text,[{"id":"job","title":"Job","description":job_text}])[0]
