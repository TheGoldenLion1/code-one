"""Correspondence with other Marvel agencies. Oldest first.
The Department only handles places and objects: it never fights, and it never takes credit.
Each memo: id, date, from, to, subject (public, cleared), paragraphs [(public, cleared)], margin note (cleared only).
A name wrapped in HIDE() is a redaction bar in the public view."""
HIDE=lambda t:("hide",t)
SH,SW,DC="S.H.I.E.L.D.","S.W.O.R.D.","Damage Control"
MEMOS=[
dict(id="cold-ferry",year="1951",date="September 3, 1951",frm="Warren Tolliver, Director",to=HIDE(SH),
 subject=("Loan request, Alaska","Your request to borrow the Cold Ferry object"),
 text=[("Thank you for your interest in the Cold Ferry Wildlife Refuge. The item you asked about is not available for loan.","You asked to borrow the object above Cold Ferry. We have no objection. It does."),
  ("Your vehicle has been returned.","Your truck has been returned. We are sorry about the knot. We do not know how to undo it either.")],
 note="They asked again in 1952, 1960 and 1977. The reply has not needed changes."),
dict(id="new-mexico",year="2011",date="2011, exact date withheld",frm="Margaret Ostrander, Director",to=HIDE(SH),
 subject=("Use of federal land, New Mexico","The hammer in New Mexico"),
 text=[("The Department was not told in advance of temporary structures placed in the desert. Please apply for a permit next time.","An object landed in the desert and cannot be lifted. Under our agreement, anything that lands on federal land belongs to the Department. You have built a laboratory around it."),
  ("The Department has experience with items of this kind and is able to advise on signs and fencing.","We have looked after an object that cannot be moved since 1951. We recommend a fence, a dull sign and no laboratory. The sign is enclosed.")],
 note="The owner collected it before the permit was processed. This is the only item on record ever returned to its owner."),
dict(id="new-york",year="2012",date="September 14, 2012",frm=DC,to="Harold Pruitt, Recovery and Collections",
 subject=("Shared cleanup, New York","One item that did not fall from the sky"),
 text=[("Debris removal in Midtown is on schedule. One item appears to belong to the Department and may be collected during business hours.","We have accounted for everything that came through the hole in the sky. One item did not. It was already under the street, and the damage only uncovered it."),
  ("It is a door. Please bring a cart.","It is a door, standing upright, with no wall. It has one of your storage labels on it, dated 1952. Something behind it has been knocking politely.")],
 note="Collected the same night. The label is genuine. The door is the one removed from our building plans. We had not wondered where it went."),
dict(id="leak",year="2014",date="April 21, 2014",frm="June Whitlock, Public Information",to="All personnel",
 subject=("Recent news coverage","Our name in the S.H.I.E.L.D. files"),
 text=[("Personnel may have seen news coverage of another agency’s records. The Department is not involved. Please refer all questions to Public Information.","S.H.I.E.L.D. has collapsed and its files are public. The Department is mentioned fourteen times. Thirteen mentions are about parking. The other says we are not worth infiltrating."),
  ("No change to normal operations is needed.","This is the best review we have ever received. Do nothing to change it.")],
 note="A reporter called about the fourteenth mention. We discussed drainage for fifty minutes. The reporter thanked me."),
dict(id="vanishing",year="2018",date="2018, eleven days after",frm="Constance Amory, Director",to="All remaining personnel",
 subject=("Changes to opening hours","Who is still here"),
 text=[("Because of reduced staffing, some areas will open later than usual. All closures remain in effect. We ask visitors for their patience.","Half of all living things are gone. Closed areas are still closed, and somebody has to stand at the gates. If you are reading this, that is you."),
  ("The Department extends its sympathy to everyone who has lost someone.","I counted us myself. We had 231 employees. The halves are equal: 116 gone and 116 remaining. An odd number cannot be divided that way. I counted again, and then I stopped.")],
 table=[("Employees before",231),("Gone",116),("Remaining",116)],
 note="One of the two people watching the line at Lantern Caves was among the gone. The log for that night still has two signatures. The line stayed tight."),
dict(id="return",year="2023",date="October 2023",frm="Harold Pruitt, Recovery and Collections",to="All returning personnel",
 subject=("Welcome back","Returning to a building that did not wait"),
 text=[("Welcome back. Please collect a new parking permit and complete a timesheet for the period of your absence.","All 116 of you have come back, each to the exact spot you left. Some of those spots are now storage. If you returned inside a locked room, remain calm and do not open anything."),
  ("The Department thanks the personnel who kept its areas closed for five years.","Walter Bexley was gone for all five years. Survey and Mapping filed its reports on time throughout, in pencil. Nobody who stayed wrote them.")],
 note="W. Bexley has reviewed the five years of surveys. They are better than the usual ones. Bexley has asked for this not to be mentioned."),
dict(id="westview",year="2023",date="November 2023",frm=SW,to="Constance Amory, Director",
 subject=("Traffic delays, New Jersey","A town that will not let anyone leave"),
 text=[("A road in New Jersey was closed for a short time and has since reopened. The Department provided general advice on closures.","We have a town in New Jersey that people cannot leave. Everyone inside seems cheerful and nobody is themselves. Has the Department dealt with a place like this before?"),
  ("The Department has no further information about Westview.","Reply from C. Amory: Yes. Do not send anyone in. Do not send anything in. Close the road, blame a gas line and wait for it to finish.")],
 note="They sent someone in."),
]
def page(v,r):
    def who(x): return r(x[1]) if isinstance(x,tuple) else x
    out=""
    for m in MEMOS:
        t=""
        if "table" in m:
            a,b,c=[n for _,n in m["table"]]
            assert b+c==a+1,"the two halves must be one more than the staff"
            t='<table class="int"><thead><tr><th scope="col">Personnel</th><th scope="col">Count</th></tr></thead><tbody>'+"".join(f'<tr><th scope="row">{k}</th><td>{n}</td></tr>' for k,n in m["table"])+"</tbody></table>"
        out+=f'''
      <article class="letter" id="{m["id"]}">
        <h2>{v(*m["subject"])}</h2>
        <dl class="facts">
          <div><dt>Date</dt><dd>{m["date"]}</dd></div>
          <div><dt>From</dt><dd>{who(m["frm"])}</dd></div>
          <div><dt>To</dt><dd>{who(m["to"])}</dd></div>
        </dl>
        {"".join(f"<p>{v(p,i)}</p>" for p,i in m["text"])}{t}
        <div class="int panel memo"><h3>Note in the margin</h3><p>{m["note"]}</p></div>
      </article>'''
    toc="".join(f'<li><a href="#{m["id"]}">{m["year"]}: {v(*m["subject"])}</a></li>' for m in MEMOS)
    return f'''
<section class="pagehead casehead">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li><a href="records.html">Reading Room</a></li><li aria-current="page">Interagency letters</li></ol></nav>
    <h1>Interagency letters</h1>
    <p>{v("Selected letters and memos on routine matters shared with other agencies.","Selected letters and memos from days when the world nearly ended. The Department was working on something else.")}</p>
  </div>
</section>
<section>
  <div class="wrap office aboutpage annual">
    <div class="panel glance">
      <h2>About these letters</h2>
      <dl class="facts">
        <div><dt>Period covered</dt><dd>1951 to 2023</dd></div>
        <div><dt>Letters</dt><dd>{len(MEMOS)}</dd></div>
        <div><dt>Held by</dt><dd><a href="office-public-information.html">Public Information</a></dd></div>
        <div><dt>Status</dt><dd>{v("Released in part","Complete. Not for release")}</dd></div>
      </dl>
    </div>
    <nav class="panel toc" aria-label="On this page">
      <h2>On this page</h2>
      <ul class="sidelist">{toc}</ul>
    </nav>
    <div class="office-main">{out}
      <p><a href="about.html#agencies">Relations with other agencies</a></p>
    </div>
  </div>
</section>'''
