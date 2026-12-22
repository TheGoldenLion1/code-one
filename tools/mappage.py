import json,os
G=json.load(open(os.path.dirname(__file__)+"/map.json"))
SH={"open":'<circle class="mark open" r="25"/>',"closed":'<path class="mark closed" d="M0-33L33 0L0 33L-33 0Z"/>',"active":'<rect class="mark active" x="-24" y="-24" width="48" height="48"/>',"recovery":'<path class="mark recovery" d="M-15-28H15L30 0L15 28H-15L-30 0Z"/>'}
SITES=[("harrow","Harrow Basin","Wyoming","closed","active"),("lantern","Lantern Caves","New Mexico","closed","active"),("cold-ferry","Cold Ferry","Alaska","closed","active"),("saint-orrin","Saint Orrin","Utah","open","closed"),("lakebed","Dry lakebed","Nevada",None,"recovery")]
def body(v):
    pins=""
    for i,(k,n,s,p,c) in enumerate(SITES,1):
        x,y=G["pts"][k]
        pub=f'<g class="pub">{SH[p]}<text class="on-{p}" y="11">{i}</text></g>' if p else ""
        pins+=f'''
        <g class="map-pin{"" if p else " int"}" data-site="{k}" tabindex="0" role="button" aria-pressed="false" aria-label="{n}, {s}" transform="translate({x} {y})">
          <circle class="hit" r="54"/><circle class="ring" r="43"/>{pub}<g class="int">{SH[c]}<text class="on-{c}" y="11">{i}</text></g>
        </g>'''
    key=lambda s,t:f'<li><svg viewBox="-36 -36 72 72" aria-hidden="true">{SH[s]}</svg>{t}</li>'
    btn="".join(f'\n        <button type="button" data-site="{k}" aria-pressed="false"{"" if p else " class=\"int\""}>{i}. {n}</button>' for i,(k,n,s,p,c) in enumerate(SITES,1))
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
      <ul class="map-legend int">{key("closed","Restricted")}{key("active","Active containment")}{key("recovery","Recovery site")}</ul>
      <p class="meta int">Dashed line indicates the bearing of Item 88-014 since October 2003.</p>
      <div class="map-list" role="group" aria-label="Locations">{btn}
      </div>
    </div>
    <div class="panel" aria-live="polite">
      <p class="meta" id="map-state"></p>
      <h2 id="map-title"></h2>
      <p class="status" id="map-status"></p>
      <p id="map-desc"></p>
      <p id="map-link"></p>
    </div>
  </div>
</section>'''
