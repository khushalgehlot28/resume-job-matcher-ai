import unittest
from src.text import tokenize,STOPWORDS
from src.tfidf import TfidfVectorizer,cosine_similarity
from src.skills import extract_skills,skill_gap
from src.matcher import rank_jobs,match_score
class TestTokenize(unittest.TestCase):
    def test_lowercase_and_stopwords(self):
        self.assertEqual(tokenize("The Python and the SQL"),["python","sql"])
        self.assertTrue(all(t not in STOPWORDS for t in tokenize("this is a test of python")))
    def test_punctuation(self): self.assertIn("react",tokenize("React, JavaScript! (HTML/CSS)"))
    def test_type_error(self):
        with self.assertRaises(TypeError): tokenize(None)
class TestScoring(unittest.TestCase):
    def test_identical_is_one(self):
        text="python machine learning pandas sql data analysis"
        self.assertAlmostEqual(match_score(text,text).score,1.0,places=6)
    def test_unrelated_is_low(self):
        r=match_score("react javascript css html frontend components","kubernetes docker aws linux deployment pipelines")
        self.assertLess(r.score,0.15)
    def test_related_beats_unrelated(self):
        resume="python pandas sql statistics dashboards"
        jobs=[{"id":"a","title":"Analyst","description":"python sql pandas statistics reporting"},
              {"id":"b","title":"Chef","description":"cooking baking kitchen recipes plating"}]
        self.assertEqual(rank_jobs(resume,jobs)[0].job_id,"a")
    def test_cosine_empty(self): self.assertEqual(cosine_similarity({},{"x":1.0}),0.0)
    def test_vectorizer_normalized(self):
        v=TfidfVectorizer().fit_transform(["python sql python","sql excel"])[0]
        self.assertAlmostEqual(sum(x*x for x in v.values()),1.0,places=6)
    def test_validation(self):
        with self.assertRaises(ValueError): rank_jobs("",[{"description":"x"}])
        with self.assertRaises(ValueError): rank_jobs("python",[])
        with self.assertRaises(ValueError): rank_jobs("python",[{"description":"  "}])
class TestSkills(unittest.TestCase):
    def test_extract_and_aliases(self):
        skills=extract_skills("I use JS, React.js and Node with PostgreSQL")
        for s in ("javascript","react","node.js","postgresql"): self.assertIn(s,skills)
    def test_no_false_positive_substring(self): self.assertNotIn("java",extract_skills("javascript only"))
    def test_node_js_does_not_imply_javascript(self):
        self.assertNotIn("javascript",extract_skills("Node.js and Express backend"))
    def test_skill_gap(self):
        gap=skill_gap("python sql git","python sql docker aws")
        self.assertEqual(gap["missing"],["aws","docker"]); self.assertEqual(gap["matched"],["python","sql"])
class TestRanking(unittest.TestCase):
    def test_ranking_order_and_shape(self):
        jobs=[{"id":"low","title":"Low","description":"cooking baking kitchen"},
              {"id":"high","title":"High","description":"react javascript css html tailwind"},
              {"id":"mid","title":"Mid","description":"react python sql"}]
        results=rank_jobs("react javascript css html tailwind git",jobs)
        self.assertEqual([r.job_id for r in results],["high","mid","low"])
        self.assertTrue(all(0<=r.score<=1 for r in results))
        self.assertEqual(results[0].to_dict()["job_id"],"high")
if __name__=="__main__": unittest.main()
