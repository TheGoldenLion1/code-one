import re,json,glob,os
from html.parser import HTMLParser
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"
VOID={"br","img","input","meta","link","path","circle","rect"}
class X(HTMLParser):
    def __init__(s,skip): super().__init__(); s.skip=skip; s.st=[]; s.out=[]
    def handle_starttag(s,t,a):
        c=(dict(a).get("class") or "").split()
        if t=='span' and 'meta' in c and not any(s.st): s.out.append('. ')
        if t not in VOID: s.st.append(t in("nav","svg","script","h1") or bool(s.skip&set(c)))
        if t not in("span","a","b","strong","em"): s.out.append(" ")
    def handle_startendtag(s,t,a): s.out.append(" ")
    def handle_endtag(s,t):
        if t in("p","h2","h3","dt","dd","li","summary","legend","td") and not any(s.st):
            last="".join(s.out[-3:]).rstrip()
            if last and last[-1].isalnum(): s.out.append(":" if t in("dt","h2") else ".")
        if t not in VOID and s.st: s.st.pop()
        if t not in("span","a","b","strong","em"): s.out.append(" ")
    def handle_data(s,d):
        if not any(s.st): s.out.append(d)
def text(h,skip):
    x=X(skip); x.feed(h); return re.sub(r"\s+"," ","".join(x.out)).strip()
X0={"glance","toc","reviewed","marking","facts","formline","nudge"}
def facts(m,skip): return " ".join(text(x,skip) for x in re.findall(r'<dl class="facts[^"]*">.*?</dl>|<p class="formline">.*?</p>',m,re.S))
def build():
    idx=[]
    for f in ["index","about","staff","records","map","notices","report","annual-report","interagency","handbook","privacy","accessibility","records-requests"]+sorted(os.path.basename(p)[:-5] for p in glob.glob(R+"case-*.html")+glob.glob(R+"office-*.html")):
        h=open(R+f+".html").read(); m=re.search(r'<main id="main">(.*?)</main>',h,re.S)[1]
        title=re.search("<title>(.*?)</title>",h)[1].split(" | ")[0]
        if f=="index": title="Home"
        no=re.search(r"DOA-\d\d-\d{3}",m)
        kind=f"Case file {no[0]}" if f.startswith("case-") else "Office" if f.startswith("office-") else "Page"
        idx.append(dict(url=f+".html",title=title,kind=kind,pub=text(m,{"int","bar"}|X0),int=text(m,{"pub"}|X0),pubFacts=facts(m,{"int"}),intFacts=facts(m,{"pub"})))
    open(R+"search-index.js","w").write("// Text of every page, used by search.html. pub is public view text, int is cleared view text.\nconst searchIndex = "+json.dumps(idx,ensure_ascii=False,indent=1)+";\n")
