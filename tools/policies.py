"""Policy pages and the "last reviewed" line.
The privacy and accessibility statements describe the real site, so keep them true."""
def policies(v): return [
dict(file="privacy",title="Privacy",
 intro=v("The Department respects the privacy of everyone who visits this site.","The Department respects the privacy of everyone who visits this site. It makes other arrangements for everyone who visits its other sites."),
 real="This is a fan fiction project, not a government website. The statements on this page about how the site handles information are true.",
 parts=[
 ("Information collected","<p>This site does not ask for or collect personal information. It has no accounts, advertising or visitor tracking, and it does not set cookies.</p>"),
 ("Report form and search","<p>The report form is part of the fiction. What you select is not sent or saved. Searches are carried out on your own device and are not sent anywhere.</p>"),
 ("Information stored on your device","<p>Your browser remembers whether you last used the public view or the cleared view. This setting stays on your device, and clearing your browser data removes it.</p>"),
 ("Hosting","<p>The site is hosted by GitHub, which may record technical information such as IP addresses when pages are requested. GitHub’s own privacy statement applies to that information.</p>"),
 (v("Questions about privacy","Personnel guidance"),"<p>"+v("Common questions are answered on the <a href=\"about.html#questions\">About page</a>.","If a visitor asks what the Department knows about them, the answer is “nothing”. For this site, that is correct.")+"</p>"),
 ]),
dict(file="accessibility",title="Accessibility",
 intro=v("The Department aims to make this site usable by everyone.","The Department aims to make this site usable by everyone, including personnel who are no longer able to describe what they see."),
 real="This is a fan fiction project, not a government website. The statements on this page about how the site works are true.",
 parts=[
 ("Features","<ul class=\"plain\"><li>Every page can be used with a keyboard alone.</li><li>Map locations have text labels, and each one is also listed as a button.</li><li>Redacted passages are announced as “redacted” by screen readers.</li><li>Pages can be enlarged and fit small screens.</li><li>Animation is turned off for visitors whose devices request reduced motion.</li></ul>"),
 ("Known limits","<p>The site has not been formally tested against an accessibility standard. Some features, including search and the cleared view, require JavaScript.</p>"),
 ("Report a problem","<p>If part of the site is difficult to use, please tell the person who shared it with you.</p>"),
 (v("Access to Department areas","Access to Department sites"),"<p>"+v("Closed areas are closed to all visitors. No exceptions are made.","The lower level of Lantern Caves has no accessible route. It has no reliable route of any kind.")+"</p>"),
 ]),
dict(file="records-requests",title="Records Requests",
 intro=v("The Department is committed to openness and makes records available whenever circumstances allow.","The Department is committed to the appearance of openness. Circumstances have allowed it eight times."),
 real="This is a fan fiction project, and no requests are accepted here. To request real U.S. government records, visit <a href=\"https://www.foia.gov/\">FOIA.gov</a>.",
 parts=[
 ("Before making a request","<p>Many records are already available in the <a href=\"records.html\">Reading Room</a>. "+v("Visitors are encouraged to look there first.","Direct requesters there first. Most do not come back.")+"</p>"),
 ("How requests are reviewed","<ol class=\"plain\"><li>"+v("The request is assigned a number.","The request is assigned a number. The requester is assigned a different one.")+"</li><li>"+v("The responsible office searches for matching records.","The responsible office confirms that the requester should not have known to ask.")+"</li><li>"+v("Public Information reviews the records before release.","Public Information removes anything that answers the question.")+"</li></ol>"),
 ("Reasons a request may be denied","<ul class=\"plain\"><li>"+v("The record does not exist.","The record exists.")+"</li><li>"+v("The record is under review.","The record has been under review since 1951.")+"</li><li>"+v("Release would affect visitor safety.","The record becomes longer each time it is read.")+"</li></ul>"),
 ("Requests in 2026","<p>"+v("The Department received 164 requests in 2026 and responded to all of them.","The Department received 164 requests in 2026 and denied 163. The remaining request was for a file on Edith Sorrel. It was submitted in her handwriting and has been referred to the Director.")+"</p>"),
 ]),
]
def body(p,v):
    parts="".join(f'\n      <h2>{h}</h2>\n      {t}' for h,t in p["parts"])
    return f'''
<section class="pagehead">
  <div class="wrap">
    <h1>{p["title"]}</h1>
    <p>{p["intro"]}</p>
  </div>
</section>
<section>
  <div class="wrap policy">
      <p class="panel">{p["real"]}</p>{parts}
  </div>
</section>'''

# file: (public date, public office, cleared text). Pages not listed use DEFAULT.
DEFAULT=("December 18, 2026","Public Information","Page last reviewed December 18, 2026, by J. Whitlock. No corrections. Several regrets.")
REVIEWED={
"about":("December 22, 2026","Public Information","Page last reviewed December 22, 2026, by J. Whitlock. No corrections. Several regrets."),
"office-public-information":("December 22, 2026","Public Information","Page last reviewed December 22, 2026, by J. Whitlock. No corrections. Several regrets."),
"handbook":("December 22, 2026","the Director","Page last reviewed December 22, 2026, by C. Amory. One rule was added during the review. It has been left in."),
"interagency":("December 22, 2026","Public Information","Page last reviewed December 22, 2026, by J. Whitlock. S.H.I.E.L.D. was not available for comment."),
"annual-report":("December 22, 2026","Public Information","Page last reviewed December 22, 2026, by J. Whitlock. Checked three times. Three different answers."),
"index":("December 22, 2026","Public Information","Page last reviewed December 22, 2026, by J. Whitlock. No corrections. Several regrets."),
"notices":("December 22, 2026","Public Information","Page last reviewed December 22, 2026, by J. Whitlock. Further notices expected."),
"records":("December 22, 2026","Public Information","Page last reviewed December 22, 2026, by J. Whitlock. Interesting parts removed."),
"report":("December 22, 2026","Public Information","Page last reviewed December 22, 2026, by J. Whitlock. Three reports arrived before the page was opened."),
"case-pell-harbor":("December 21, 2026","Field Operations","Page last reviewed December 21, 2026, by R. Dufresne, by lamplight. No lamp was brought."),
"case-section-40":("December 21, 2026","Field Operations","Page last reviewed December 21, 2026, by J. Whitlock. The review was interrupted by a call."),
"case-cold-ferry":("August 14, 2026","Field Operations","Page last reviewed August 14, 2026, by R. Dufresne. Object confirmed in place."),
"case-harrow-basin":("December 18, 2026","Survey and Mapping","Page last reviewed December 18, 2026, by R. Dufresne, who was asked not to."),
"case-lantern-caves":("June 5, 2026","Survey and Mapping","Page last reviewed December 21, 2026, by E. Sorrel. This entry cannot be removed."),
"case-lakebed-compass":("December 21, 2026","Recovery and Collections","Page last reviewed December 21, 2026, at 8:17 p.m., by H. Pruitt. Needle steady."),
"case-saint-orrin":("December 1, 2026","Field Operations","Page last reviewed December 1, 2026, by fifteen people. Fourteen were expected."),
"case-staff-guidance":("December 18, 2026","Public Information","Page last reviewed December 18, 2026, by J. Whitlock. Drainage remains approved."),
"office-director":("December 22, 2026","Office of the Director","Page last reviewed December 22, 2026, by C. Amory. One file still outstanding."),
"office-field-operations":("December 22, 2026","Field Operations","Page last reviewed December 22, 2026, by R. Dufresne. Personnel count correct."),
"office-recovery-and-collections":("December 22, 2026","Recovery and Collections","Page last reviewed December 22, 2026, by H. Pruitt, in person, alone."),
"office-survey-and-mapping":("December 22, 2026","Survey and Mapping","Page last reviewed December 22, 2026, by W. Bexley. Corrections were already made when the page was opened."),
"map":("December 22, 2026","Survey and Mapping","Page last reviewed December 22, 2026, by W. Bexley. One location has moved. The map has not."),
}
def reviewed(f,v):
    if f in("404.html","search.html"): return ""
    d,o,i=REVIEWED.get(f[:-5],DEFAULT)
    o=o if o.startswith("Office of") else "Office of "+o
    return f'\n<div class="wrap reviewed"><p>{v(f"Page last reviewed {d}, by the {o}.",i)}</p></div>'
