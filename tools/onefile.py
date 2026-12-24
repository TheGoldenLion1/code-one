"""Bundles the whole site into doa-website.html, one file for sending or viewing offline.

Run after build.py: python3 tools/onefile.py (needs Pillow)
"""
import re,base64,io,os,glob
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"; rd=lambda f:open(R+f).read()
h=rd("index.html"); pages=["index","about","staff","records","map","notices","report","annual-report","interagency","handbook","privacy","accessibility","records-requests","search"]+sorted(os.path.basename(f)[:-5] for f in glob.glob(R+"case-*.html")+glob.glob(R+"office-*.html")+glob.glob(R+"file-*.html"))
body="".join(f'<div data-page="{p}"{"" if p=="index" else " hidden"}>'+re.search(r'<main id="main">(.*?)</main>',rd(p+".html"),re.S)[1]+'</div>' for p in pages)
h=re.sub(r'(<main id="main">).*?(</main>)',lambda m:m[1]+body+m[2],h,flags=re.S)
router='''
const siteForm=document.querySelector(".sitesearch");
function goSearch(e){e.preventDefault();document.querySelectorAll("[data-page]").forEach(p=>p.hidden=p.dataset.page!=="search");document.querySelectorAll(".mainnav a").forEach(n=>n.removeAttribute("aria-current"));runSearch(siteInput.value);scrollTo(0,0)}
siteForm.querySelector("button").addEventListener("click",goSearch);
siteInput.addEventListener("keydown",e=>{if(e.key==="Enter")goSearch(e)});
document.querySelector("#report .button").addEventListener("click",e=>{e.preventDefault();form.dispatchEvent(new Event("submit",{cancelable:true}))});
document.addEventListener("click",e=>{
  const a=e.target.closest("a[href]"); if(!a)return;
  const m=a.getAttribute("href").match(/^(?:([\\w-]+)\\.html)?(?:#(.+))?$/); if(!m)return;
  e.preventDefault();
  if(m[1]){
    root.classList.remove("show-search");
    document.querySelectorAll("[data-page]").forEach(p=>p.hidden=p.dataset.page!==m[1]);
    const top=(/^(case-|annual-|interagency|handbook|records-requests)/.test(m[1])?"records.html":/^office-/.test(m[1])?"about.html#offices":/^staff/.test(m[1])?"about.html":m[1]+".html");
    document.querySelectorAll("#menu-links>li").forEach(li=>{const here=li.firstElementChild.getAttribute("href")===top;li.querySelectorAll("a").forEach((n,i)=>{const h=n.getAttribute("href");here&&(i===0||h===m[1]+".html"&&h!==top)?n.setAttribute("aria-current","page"):n.removeAttribute("aria-current")})});
    scrollTo(0,0);
  }
  const t=m[2]&&document.getElementById(m[2]);
  if(t){if(t.matches(".doc"))t.open=true;t.scrollIntoView()}
});'''
h=re.sub(r'(style\.css|script\.js|search-index\.js)\?v=\w+',r'\1',h)
h=h.replace('<link rel="stylesheet" href="style.css">',"<style>"+rd("style.css")+"</style>")
h=h.replace('  <script src="script.js" defer></script>\n','')
h=h.replace("</body>","<script>"+rd("search-index.js")+rd("script.js")+router+"</script>\n</body>")
h=re.sub(r'@font-face\{.*?\}\n','',h)
h=re.sub(r'  <meta (property="og|name="twitter).*?\n','',h)
h=re.sub(r'  <link rel="icon".*?\n','  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@400;700&family=Merriweather:ital,wght@0,400;0,700;0,800;1,400&family=Public+Sans:wght@400;500;600;700;800&display=swap">\n',h)
h=re.sub(r'src="assets/seal(-small)?\.webp"','data-seal',h)
for p in pages: h=h.replace(f'<div data-page="{p}"',f'\n<!-- ===== PAGE: {p} ===== -->\n<div data-page="{p}"')
b=io.BytesIO(); Image.open(R+"assets/seal.webp").resize((360,360),Image.LANCZOS).save(b,"WEBP",quality=55)
seal="data:image/webp;base64,"+base64.b64encode(b.getvalue()).decode()
h=h.replace("<head>","""<head>
  <!--
    Department of Anomalous Affairs: the whole site in one file. Fan fiction.
    Each page is a <div data-page="name">. Link to one with href="name.html".
    class="pub" is public view text. class="int" is cleared view text.
    The long line at the very end is the seal image. Leave it as it is.
  -->""",1)
h=h.replace("</body>",f'<!-- ===== SEAL IMAGE: do not edit ===== -->\n<script>document.querySelectorAll("[data-seal]").forEach(i=>i.src="{seal}")</script>\n</body>')
open(R+"doa-website.html","w").write(h); print("Wrote doa-website.html")
