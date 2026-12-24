"""The employee handbook. It covers ordinary office life, not adventures.
Each rule: year added, public text, cleared text. Leave the cleared text out when the rule is
the same in both views. Several should be, because plain rules make the odd ones work.
Never explain a rule. The year is the only clue."""
from collections import Counter
import handbooktext as HT
SECTIONS=[
("attendance","Attendance",[
 (1947,"Work begins at 8:00 a.m. Sign in on arrival and sign out when leaving."),
 (1974,"Timesheets are due every Friday.","Timesheets are due every Friday. Time lost at a site is paid. Time gained is not."),
 (1974,"Report errors in the staff list to your supervisor.","The staff list is one name longer than the staff. Do not correct it."),
 (2003,"Supervisors confirm attendance twice a day.","Supervisors count the room twice a day. If the second number is higher, record the second number."),
]),
("equipment","Clothing and equipment",[
 (1947,"Uniforms must be clean and in good repair."),
 (1951,"Return borrowed equipment by the end of the day.","Return borrowed equipment by the end of the day. If it has already returned, sign for it."),
 (1961,"Personal cameras are not needed at work.","Personal cameras are not permitted. If you find a photograph of yourself at work, hand it in. Do not check the date."),
 (1991,"Complete all forms in ink.","Complete all forms in ink. Entries in pencil are not yours to change."),
]),
("field-work","Field work",[
 (1947,"Carry water, a map and a first aid kit."),
 (1953,"Return to your vehicle by the marked trail.","Return by the trail you arrived on. If it is not there, sit down and wait for it."),
 (1962,"Name badges are not worn at Harrow Basin.","Names are not used at Harrow Basin. If you hear yours, it was not a colleague."),
 (1974,"Work in pairs.","Work in pairs. Before leaving, confirm that it is the same pair."),
 (1974,"Lunch is thirty minutes.","Lunch is thirty minutes. Use two watches."),
 (2026,"Take lost property to Visitor Services by the end of the day.","Take lost property to Visitor Services by the end of the day. If it is a person, stay with them until they are met."),
]),
("telephones","Telephones",[
 (1951,"Keep calls short and polite."),
 (1979,"Answer by the third ring.","Answer by the third ring. This does not apply where there is no telephone."),
 (2004,"Transfer calls you are unable to answer.","If a caller asks what year it is, tell the truth and transfer the call to J. Whitlock."),
]),
("storage","Storage rooms",[
 (1947,"Refer to objects by number.","Refer to objects by number. This was the first rule. The person who wrote it broke it in 1959."),
 (1952,"Knock before entering a storage room.","Knock before entering a storage room. If there is an answer, do not enter."),
 (1958,"Food is not permitted in storage rooms.","Food is not permitted in storage rooms. Do not leave any, even when asked politely."),
]),
("shared-spaces","Shared spaces",[
 (1971,"Do not hang pictures in the hallway.","Do not hang pictures over the outline in the hallway. They do not stay up."),
 (1991,"Wash your own cup.","Wash your own cup. The extra one has already been washed."),
 (2009,"Label food in the refrigerator. Unlabeled food is thrown away on Fridays."),
 (2026,"Report faults in the building to Facilities and Grounds.","Report faults to Facilities and Grounds. An extra room is not a fault."),
]),
("leave","Leave and retirement",[
 (1947,"Request leave two weeks in advance."),
 (1974,"Long absences are approved by the Office of the Director.","Personnel who disappear keep their desk, their position and their place on the duty roster. This rule was written for one person. In 2018 it was used for 116 more."),
 (2014,"Return keys and identification on your last day.","Return keys and identification on your last day, and confirm your age. It is acceptable if it has not changed."),
 (2026,"Some dates may not be available for leave.","Leave will not be approved for March 9, 2027. All offices will be staffed. Bring nothing with your name on it."),
]),
]
def page(v):
    # A single text is the same in both views
    w=lambda t:t[0] if len(t)==1 else v(*t)
    R=lambda items:'<ul class="rows">'+"".join(f"<li><h3>{a}</h3><p>{v(p,i)}</p></li>" for a,p,i in items)+"</ul>"
    ids=[f"{i}.{k}" for i,s in enumerate(SECTIONS,1) for k in range(1,len(s[2])+1)]
    assert ids==list(HT.GUIDE),"handbooktext.py needs guidance for every rule, in order"
    years=sorted(Counter(x[0] for s in SECTIONS for x in s[2]).items())
    out=""; toc=""; n=0
    for i,(slug,title,rules) in enumerate(SECTIONS,1):
        assert [x[0] for x in rules]==sorted(x[0] for x in rules),(slug,"rules go in the order they were added")
        n+=len(rules)
        toc+=f'<li><a href="#{slug}">{i}. {title}</a></li>'
        out+=f'''
      <h2 id="{slug}">{i}. {title}</h2>
      <p>{w(HT.SECTION[slug][0])}</p>
      <div class="folded rules">
{chr(10).join(f'        <details class="doc" id="rule-{i}-{k}"><summary><span class="meta">Rule {i}.{k}. Added {x[0]}</span> <b>{x[1] if len(x)==2 else v(x[1],x[2])}</b></summary><div><p>{w(HT.GUIDE[f"{i}.{k}"])}</p></div></details>' for k,x in enumerate(rules,1))}
      </div>
      <p class="meta tablenote">Questions about this section: ask <a href="office-{HT.SECTION[slug][1][1]}.html">{HT.SECTION[slug][1][0]}</a>.</p>'''
    k=len(SECTIONS)+1
    return f'''
<section class="pagehead casehead">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li><a href="records.html">Reading Room</a></li><li aria-current="page">Employee handbook</li></ol></nav>
    <h1>Employee handbook</h1>
    <p>{v("Rules on attendance, equipment, leave and the use of shared spaces. The handbook is published so that the public may see how the Department works.","Rules on attendance, equipment, leave and the use of shared spaces. Each was added for a reason, which will not be given.")}</p>
  </div>
</section>
<section>
  <div class="wrap office aboutpage annual">
    <div class="panel glance">
      <h2>About this handbook</h2>
      <dl class="facts">
        <div><dt>First issued</dt><dd>{v("1947","1947, on one page")}</dd></div>
        <div><dt>Current edition</dt><dd>December 2026</dd></div>
        <div><dt>Rules</dt><dd>{v(str(n),f"{n}, and section {k}")}</dd></div>
        <div><dt>Issued by</dt><dd><a href="office-director.html">Office of the Director</a></dd></div>
        <div><dt>Applies to</dt><dd>{v("All personnel","All personnel, present or not")}</dd></div>
      </dl>
    </div>
    <nav class="panel toc" aria-label="On this page">
      <h2>On this page</h2>
      <ul class="sidelist"><li><a href="#using">Using this handbook</a></li><li><a href="#first">Your first month</a></li>{toc}<li><a href="#reserved">{k}. {v("Reserved","Untitled")}</a></li><li><a href="#asking">Questions and exceptions</a></li><li><a href="#changes">Changes to the rules</a></li><li><a href="#signature">Signature page</a></li></ul>
    </nav>
    <div class="office-main">
      <h2 id="using">Using this handbook</h2>
      {" ".join(f"<p>{v(*p)}</p>" for p in HT.START)}
      <h2 id="first">Your first month</h2>
      {R(HT.FIRST)}{out}
      <h2 id="reserved">{k}. {v("Reserved","Untitled")}</h2>
      <p>{v("This section is reserved for future use.","This section was written between 1959 and 1971. The page is blank, and it is still in force.")}</p>
      <h2 id="asking">Questions and exceptions</h2>
      {R(HT.ASKING)}
      <h2 id="changes">Changes to the rules</h2>
      <p>{v(*HT.CHANGES)}</p>
      <table><thead><tr><th scope="col">Year</th><th scope="col">Rules added</th></tr></thead><tbody>{"".join(f'<tr><th scope="row">{y}</th><td>{c}</td></tr>' for y,c in years)}</tbody><tfoot><tr><th scope="row">Total</th><td>{n}</td></tr></tfoot></table>
      <p class="meta tablenote">{v(*HT.CHANGES_NOTE)}</p>
      <div class="panel memo message" id="signature">
        <h2>Signature page</h2>
        <p>{v("Personnel sign this page to confirm that they have read the handbook. Signed copies are kept on file.","Personnel sign this page to confirm that they read the handbook alone. If your copy is already signed, sign below.")}</p>
      </div>
    </div>
  </div>
</section>'''
