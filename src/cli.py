"""CLI: python3 -m src.cli [--resume FILE] [--jobs FILE] [--resume-index N] [--json]
Defaults to the bundled fictional sample data."""
import argparse,json,sys
from pathlib import Path
from .matcher import rank_jobs
ROOT=Path(__file__).resolve().parent.parent
def load_sample(): return json.loads((ROOT/"data"/"sample_data.json").read_text(encoding="utf-8"))
def main(argv=None):
    p=argparse.ArgumentParser(description="Rank job descriptions against a resume (TF-IDF + cosine).")
    p.add_argument("--resume",help="Path to a plain-text resume file")
    p.add_argument("--jobs",help="Path to a JSON file: list of {id,title,description}")
    p.add_argument("--resume-index",type=int,default=0,help="Which sample resume to use (default 0)")
    p.add_argument("--json",action="store_true",help="Print JSON instead of a table")
    args=p.parse_args(argv)
    try:
        sample=load_sample()
        if args.resume: resume=Path(args.resume).read_text(encoding="utf-8"); name=args.resume
        else:
            if not 0<=args.resume_index<len(sample["resumes"]): raise ValueError("resume-index out of range")
            r=sample["resumes"][args.resume_index]; resume,name=r["text"],r["name"]
        jobs=json.loads(Path(args.jobs).read_text(encoding="utf-8")) if args.jobs else sample["jobs"]
        if isinstance(jobs,dict): jobs=jobs.get("jobs",[])
        results=rank_jobs(resume,jobs)
    except (OSError,ValueError,json.JSONDecodeError) as exc:
        print(f"Error: {exc}",file=sys.stderr); return 1
    if args.json: print(json.dumps([r.to_dict() for r in results],indent=2)); return 0
    print(f"Resume: {name}\nRanked matches (TF-IDF cosine similarity):")
    for i,r in enumerate(results,1):
        print(f"{i}. {r.title} - {r.score_percent}%")
        print(f"   matched skills: {', '.join(r.matched_skills) or 'none'}")
        print(f"   skill gaps:     {', '.join(r.missing_skills) or 'none'}")
    return 0
if __name__=="__main__": raise SystemExit(main())
