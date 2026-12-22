"""The employee handbook. It covers ordinary office life, not adventures.
Each rule: year added, public text, cleared text. Leave the cleared text out when the rule is
the same in both views. Several should be, because plain rules make the odd ones work.
Never explain a rule. The year is the only clue."""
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
 (2026,"Take lost property to Visitor Services by the end of the day.","Take lost property to Visitor Services by the end of the day. If it is a person, stay until somebody comes."),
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
 (1991,"Wash your own cup.","Wash your own cup. The extra one is being washed by somebody."),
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
    out=""; toc=""; n=0
    for i,(slug,title,rules) in enumerate(SECTIONS,1):
        assert [x[0] for x in rules]==sorted(x[0] for x in rules),(slug,"rules go in the order they were added")
        n+=len(rules)
        toc+=f'<li><a href="#{slug}">{i}. {title}</a></li>'
        out+=f'''
      <h2 id="{slug}">{i}. {title}</h2>
      <ol class="rows exhibits rules">
{chr(10).join(f'        <li><h3>Rule {i}.{k}<span class="meta">Added {x[0]}</span></h3><p>{x[1] if len(x)==2 else v(x[1],x[2])}</p></li>' for k,x in enumerate(rules,1))}
      </ol>'''
    k=len(SECTIONS)+1
    return f'''
<section class="pagehead casehead">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li><a href="records.html">Reading Room</a></li><li aria-current="page">Employee handbook</li></ol></nav>
    <h1>Employee handbook</h1>
    <p>{v("Rules on attendance, equipment, leave and the use of shared spaces. Published so that the public may see how the Department works.","Rules on attendance, equipment, leave and the use of shared spaces. Each was added for a reason. Please do not ask for it.")}</p>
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
      <ul class="sidelist">{toc}<li><a href="#reserved">{k}. {v("Reserved","Untitled")}</a></li><li><a href="#signature">Signature page</a></li></ul>
    </nav>
    <div class="office-main">{out}
      <h2 id="reserved">{k}. {v("Reserved","Untitled")}</h2>
      <p>{v("This section is reserved for future use.","This section was written between 1959 and 1971. The page is blank. It is still in force.")}</p>
      <div class="panel memo message" id="signature">
        <h2>Signature page</h2>
        <p>{v("Personnel sign this page to confirm that they have read the handbook. Signed copies are kept on file.","Personnel sign this page to confirm that they read the handbook alone. If your copy is already signed, sign below.")}</p>
      </div>
    </div>
  </div>
</section>'''
