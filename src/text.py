"""Tokenization utilities."""
import re
STOPWORDS=frozenset("""a an and are as at be by for from has have in is it its of on or that the to was were will with you your we our they their this these those who what when where which while can should would could may might must shall do does did done i he she them us me my his her""".split())
_TOKEN=re.compile(r"[a-z0-9][a-z0-9+#.\-]*")
def tokenize(text):
    """Lowercase, extract word tokens, drop stopwords/short noise. Raises TypeError on non-str."""
    if not isinstance(text,str): raise TypeError("text must be a string")
    out=[]
    for tok in _TOKEN.findall(text.lower()):
        tok=tok.strip(".-")
        if len(tok)>=2 and tok not in STOPWORDS: out.append(tok)
    return out
