import json,os
G=json.load(open(os.path.dirname(__file__)+"/map.json"))
SH={"open":'<circle class="mark open" r="25"/>',"closed":'<path class="mark closed" d="M0-33L33 0L0 33L-33 0Z"/>',"active":'<rect class="mark active" x="-24" y="-24" width="48" height="48"/>',"watch":'<path class="mark watch" d="M0-34L34 26H-34Z"/>',"recovery":'<path class="mark recovery" d="M-15-28H15L30 0L15 28H-15L-30 0Z"/>'}
SITES=[("harrow","Harrow Basin","Wyoming","closed","active"),("lantern","Lantern Caves","New Mexico","closed","active"),("cold-ferry","Cold Ferry","Alaska","closed","active"),("saint-orrin","Saint Orrin","Utah","open","closed"),("lakebed","Dry lakebed","Nevada",None,"recovery"),
 ("pell-harbor","Pell Harbor","Maine","open","watch"),("station-island","Station Island","Michigan","open","watch"),("bitter-fork","Bitter Fork Trail","West Virginia","open","watch"),("marrow-swamp","Marrow Swamp","Georgia","open","watch"),("section-40","Section 40","Kansas","open","watch")]
# Closures are numbered. Places under observation use letters, so the public map never shows a gap where Nevada is.
LABEL=lambda i:str(i) if i<6 else "ABCDE"[i-6]
CLASSES=[
("Open","Visitors are welcome during posted hours.","No Department interest, or none that visitors have noticed."),
("Closed or limited","Access is restricted for safety, maintenance or wildlife protection.","The site is contained. It is not expected to improve."),
("Under observation","This classification is for internal use.","The site is harmless so far. Personnel visit twice a year and compare notes with the previous visit."),
]
VISIT=[
("Check the notices","Conditions can change at short notice. See <a href=\"notices.html\">current notices</a>.","Conditions can change while they are being read. See <a href=\"notices.html\">current alerts</a>."),
("Use a current map","Older maps may not show recent changes.","Older maps may show places that have asked to be left off."),
("Tell someone your route","Let someone know when you expect to return.","Let someone know how many of you there are."),
("Report anything unusual","Use the <a href=\"report.html\">report form</a>.","Direct visitors to the <a href=\"report.html\">report form</a>. Do not agree with them.")]
T=lambda s:20 if s=="watch" else 11
def body(v):
    table=lambda rows:"".join(f"<li><h3>{a}</h3><p>{v(p,i)}</p></li>" for a,p,i in rows)
    pins=""
    for i,(k,n,s,p,c) in enumerate(SITES,1):
        x,y=G["pts"][k]
        pub=f'<g class="pub">{SH[p]}<text class="on-{p}" y="{T(p)}">{LABEL(i)}</text></g>' if p else ""
        pins+=f'''
        <g class="map-pin{"" if p else " int"}" data-site="{k}" tabindex="0" role="button" aria-pressed="false" aria-label="{n}, {s}" transform="translate({x} {y})">
          <circle class="hit" r="54"/><circle class="ring" r="43"/>{pub}<g class="int">{SH[c]}<text class="on-{c}" y="{T(c)}">{LABEL(i)}</text></g>
        </g>'''
    key=lambda s,t:f'<li><svg viewBox="-36 -36 72 72" aria-hidden="true">{SH[s]}</svg>{t}</li>'
    btn="".join(f'\n        <button type="button" data-site="{k}" aria-pressed="false"{"" if p else " class=\"int\""}>{LABEL(i)}. {n}</button>' for i,(k,n,s,p,c) in enumerate(SITES,1))
    a,b=G["pts"]["lakebed"],G["pts"]["saint-orrin"]
    return f'''
<section class="pagehead">
  <div class="wrap">
    <h1>{v("Closures map","Site map")}</h1>
    <p>{v("Select a location to view current visitor advisories and seasonal closures.","Select a site to view its containment status. This map must not be removed from Department premises.")}</p>
  </div>
</section>
<section>
  <div class="wrap map-wrap">
    <div>
      <svg class="map-svg" viewBox="0 0 975 610" role="group" aria-label="Map of the United States with Department locations">
        <path class="map-land" d="{G["land"]}"/>
        <path class="map-lines" d="{G["lines"]}"/>
        <path class="map-bearing int" d="M{a[0]} {a[1]}L{b[0]} {b[1]}"/>{pins}
      </svg>
      <ul class="map-legend pub">{key("open","Open")}{key("closed","Closed or limited")}</ul>
      <ul class="map-legend int">{key("closed","Restricted")}{key("active","Active containment")}{key("watch","Under observation")}{key("recovery","Recovery site")}</ul>
      <p class="meta int">Dashed line indicates the bearing of Item 88-014 since October 2003.</p>
      <div class="map-list" role="group" aria-label="Locations">{btn}
      </div>
    </div>
    <div class="panel" aria-live="polite">
      <p class="meta" id="map-state"></p>
      <h2 id="map-title"></h2>
      <p class="status" id="map-status"></p>
      <p id="map-desc"></p>
      <dl class="facts" id="map-facts"></dl>
      <p id="map-link"></p>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <h2>How areas are classified</h2>
    <ul class="rows">{"".join(f"<li{' class=int' if a=='Under observation' else ''}><h3>{a}</h3><p>{v(p,i)}</p></li>" for a,p,i in CLASSES)}</ul>
  </div>
</section>
<section>
  <div class="wrap">
    <h2>{v("Before you visit","Advice given to visitors")}</h2>
    <ul class="rows">{table(VISIT)}</ul>
  </div>
</section>'''
