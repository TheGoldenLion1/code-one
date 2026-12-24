"""Policy pages and the "last reviewed" line.
The privacy and accessibility statements describe the real site, so keep them true."""
from policytext import policies
def body(p,v):
    title,facts=p["glance"]
    parts="".join(f'\n      <h2 id="{i}">{h}</h2>\n      {x}' for i,h,x in p["parts"])
    return f'''
<section class="pagehead">
  <div class="wrap">
    <h1>{p["title"]}</h1>
    <p>{p["intro"]}</p>
  </div>
</section>
<section class="policypage">
  <div class="wrap office aboutpage annual">
    <div class="panel glance">
      <h2>{title}</h2>
      <dl class="facts">{"".join(f"<div><dt>{x}</dt><dd>{y}</dd></div>" for x,y in facts)}</dl>
    </div>
    <nav class="panel toc" aria-label="On this page">
      <h2>On this page</h2>
      <ul class="sidelist">{"".join(f'<li><a href="#{i}">{h}</a></li>' for i,h,_ in p["parts"])}</ul>
    </nav>
    <div class="office-main">
      <p class="panel real">{p["real"]}</p>{parts}
    </div>
  </div>
</section>'''

# file: (public date, public office, cleared text). Pages not listed use DEFAULT.
# Spread the dates out, use working days, and never date a page earlier than something it mentions.
# privacy and accessibility must show the true date they were last checked.
DEFAULT=("December 18, 2026","Public Information","Page last reviewed December 18, 2026, by J. Whitlock. No corrections. Several regrets.")
REVIEWED={
"privacy":("December 24, 2026","Public Information","Page last reviewed December 24, 2026, by J. Whitlock. Nothing is known about you. This was checked."),
"accessibility":("December 22, 2026","Public Information","Page last reviewed December 22, 2026, by J. Whitlock. All pages could be reached. One of them reached back."),
"records-requests":("December 22, 2026","Public Information","Page last reviewed December 22, 2026, by J. Whitlock. A request for this page arrived during the review."),
"about":("December 21, 2026","Public Information","Page last reviewed December 21, 2026, by J. Whitlock. No corrections. Several regrets."),
"office-public-information":("December 21, 2026","Public Information","Page last reviewed December 21, 2026, by J. Whitlock. No corrections. Several regrets."),
"handbook":("December 15, 2026","the Director","Page last reviewed December 15, 2026, by C. Amory. One rule was added during the review. It has been left in."),
"interagency":("March 3, 2026","Public Information","Page last reviewed March 3, 2026, by J. Whitlock. S.H.I.E.L.D. was not available for comment."),
"annual-report":("December 24, 2026","Public Information","Page last reviewed December 24, 2026, by J. Whitlock. Checked three times. Three different answers."),
"index":("December 22, 2026","Public Information","Page last reviewed December 22, 2026, by J. Whitlock. It says nothing. It took all day."),
"notices":("December 22, 2026","Public Information","Page last reviewed December 22, 2026, by J. Whitlock. Further notices expected."),
"records":("December 22, 2026","Public Information","Page last reviewed December 22, 2026, by J. Whitlock. Interesting parts removed."),
"report":("December 21, 2026","Public Information","Page last reviewed December 21, 2026, by J. Whitlock. Three reports arrived before the page was opened."),
"case-bitter-fork":("December 14, 2026","Survey and Mapping","Page last reviewed December 23, 2026, by T. Hadley, who believes that it is still the 21st."),
"case-hollis-gap":("December 17, 2026","Field Operations","Page last reviewed December 22, 2026, by R. Dufresne, between 9:40 and 9:55 p.m."),
"case-tamsen-ridge":("December 18, 2026","Field Operations","Page last reviewed December 24, 2026, by R. Dufresne, in light rain, as expected."),
"case-quill-flat":("December 17, 2026","Survey and Mapping","Page last reviewed December 24, 2026, by W. Bexley. The marker did not require any changes."),
"case-lake-ansel":("December 18, 2026","Field Operations","Page last reviewed December 24, 2026, by R. Dufresne, from the shore."),
"case-marrow-swamp":("December 15, 2026","Field Operations","Page last reviewed December 23, 2026, by R. Dufresne. Towels have been ordered."),
"case-station-island":("December 10, 2026","Field Operations","Page last reviewed December 23, 2026, by R. Dufresne, over tea. The review began at noon."),
"case-pell-harbor":("December 7, 2026","Field Operations","Page last reviewed December 21, 2026, by R. Dufresne, by lamplight. No lamp was brought."),
"case-section-40":("December 8, 2026","Field Operations","Page last reviewed December 21, 2026, by J. Whitlock. The review was interrupted by a call."),
"case-cold-ferry":("August 17, 2026","Field Operations","Page last reviewed August 17, 2026, by R. Dufresne. Object confirmed in place."),
"case-harrow-basin":("December 18, 2026","Survey and Mapping","Page last reviewed December 22, 2026, by R. Dufresne, who was asked not to."),
"case-lantern-caves":("June 8, 2026","Survey and Mapping","Page last reviewed December 21, 2026, by E. Sorrel. This entry cannot be removed."),
"case-lakebed-compass":("December 21, 2026","Recovery and Collections","Page last reviewed December 21, 2026, at 8:17 p.m., by H. Pruitt. Needle steady."),
"case-saint-orrin":("November 23, 2026","Field Operations","Page last reviewed November 23, 2026, by fifteen people. Fourteen were expected."),
"case-staff-guidance":("June 9, 2026","Public Information","Page last reviewed June 9, 2026, by J. Whitlock. Drainage remains approved."),
"office-visitor-services":("December 4, 2026","Visitor Services","Page last reviewed December 4, 2026, by R. Calloway, who asked how the reader is."),
"office-facilities-and-grounds":("December 7, 2026","Facilities and Grounds","Page last reviewed December 7, 2026, by O. Marsh. The waiting room has still not been found."),
"staff":("December 10, 2026","Public Information","Page last reviewed December 10, 2026, by J. Whitlock. One profile was already here."),
"office-director":("December 17, 2026","Office of the Director","Page last reviewed December 17, 2026, by C. Amory. One file still outstanding."),
"office-field-operations":("December 9, 2026","Field Operations","Page last reviewed December 9, 2026, by R. Dufresne. Personnel count correct."),
"office-recovery-and-collections":("December 11, 2026","Recovery and Collections","Page last reviewed December 11, 2026, by H. Pruitt, in person, alone."),
"office-survey-and-mapping":("December 16, 2026","Survey and Mapping","Page last reviewed December 16, 2026, by W. Bexley. Corrections were already made when the page was opened."),
"map":("December 21, 2026","Survey and Mapping","Page last reviewed December 21, 2026, by W. Bexley. One location has moved. The map has not."),
}
def reviewed(f,v):
    if f in("404.html","search.html") or f.startswith("file-"): return ""
    d,o,i=REVIEWED.get(f[:-5],DEFAULT)
    o=o if o.startswith("Office of") else "Office of "+o
    return f'\n<div class="wrap reviewed"><p>{v(f"Page last reviewed {d}, by the {o}.",i)}</p></div>'
