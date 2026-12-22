"""The 2026 annual report. Every public table must add up. Every cleared table must not,
and the note under it says why. The checks at the bottom of tables() enforce both."""
def num(x): return f"{x:,}"
def tables():
    # id, title, columns, rows (label, public, cleared; public None means cleared view only), printed total (public, cleared), note
    T=[
    ("staff","Personnel by office","Employees",[
      ("Office of the Director",12,12),("Field Operations",140,140),("Recovery and Collections",38,38),("Survey and Mapping",26,27),("Public Information",19,19)],(235,235),
      ("Figures do not include vacancies.","The offices add up to 236. The Department has 235 employees. Payroll has been told to stop asking.")),
    ("reports","Reports received from the public","Reports",[
      ("Unexplained lights",412,412),("Unusual sounds",287,287),("Animals",231,231),("Objects",198,198),("Differences in elapsed time",76,76),("Telephone calls",None,1)],(1204,1204),
      ("Every report received a response.","The types add up to 1,205. The extra call was logged on December 21 by an employee who does not remember answering.")),
    ("explanations","Explanations issued","Uses",[
      ("Drainage",388,388),("Wildlife",274,274),("Trail maintenance",201,201),("Weather",187,187),("Reflected light",96,96),("Clerical error",58,59)],(1204,1204),
      ("One explanation is issued for each report.","The explanations add up to 1,205. One was issued before the report it explains. The report has not arrived yet.")),
    ("collections","Objects in secure storage","Objects",[
      ("In storage on January 1",412,412),("Recovered during the year",7,7),("Returned to owners",0,0)],(419,420),
      ("Counted by hand on December 21.","The count found 420. The extra object has a number, a label and its own room. Nobody recovered it.")),
    ("spending","Spending by activity (percent)","Share",[
      ("Fencing and signs",31,31),("Road and trail maintenance",24,24),("Secure storage",19,19),("Surveys and maps",14,14),("Public information",8,8),("Administration",4,4),("Survey line and pencils",None,1)],(100,100),
      ("Figures are rounded.","The activities add up to 101. The last item is requested each year in the same handwriting, and has always been approved.")),
    ]
    for i,_,_,rows,(p,c),_ in T:
        assert sum(r[1] or 0 for r in rows)==p,(i,"public table must add up")
        assert sum(r[2] for r in rows)!=c,(i,"cleared table must not add up")
    return T
MONTHS=[
("March","Harrow Basin is closed for trail maintenance.","The hum at Harrow Basin resumes after sixty-three years."),
("June","Summer tours of Lantern Caves begin.","The lower level of Lantern Caves deepens by four inches because of a telephone."),
("August","The flight restriction at Cold Ferry is renewed.","Two cables tie themselves at Cold Ferry, seventy-five years late."),
("October","The annual visitor survey is completed at Saint Orrin.","One of fifteen visitors ties a knot. The interviewer cannot say which."),
("December","Two records are added to the Reading Room. The Harrow Basin closure is extended.","The voice at Harrow Basin begins to count. Two records are released by nobody."),
]
def page(v,notices):
    same=lambda p,c:p if p==c else v(p,c)
    T=tables(); out=""
    for i,t,col,rows,(p,c),note in T:
        body="".join(f'<tr class="int"><th scope="row">{a}</th><td>{num(y)}</td></tr>' if x is None else f'<tr><th scope="row">{a}</th><td>{same(num(x),num(y))}</td></tr>' for a,x,y in rows)
        out+=f'''
      <h2 id="{i}">{t}</h2>
      <table>
        <thead><tr><th scope="col">Category</th><th scope="col">{col}</th></tr></thead>
        <tbody>{body}</tbody>
        <tfoot><tr><th scope="row">Total</th><td>{same(num(p),num(c))}</td></tr></tfoot>
      </table>
      <p class="meta tablenote">{v("Note: "+note[0],"Note: "+note[1])}</p>'''
    toc=[("message","Message from the Director"),("year","The year in review")]+[(i,t.replace(" (percent)","")) for i,t,*_ in T]+[("requests","Records requests")]
    return f'''
<section class="pagehead casehead">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li><a href="records.html">Reading Room</a></li><li aria-current="page">Annual report</li></ol></nav>
    <h1>Annual report, 2026</h1>
    <p>{v("A summary of the Department’s work during the year. All figures have been reviewed for accuracy.","A summary of the Department’s work during the year. All figures have been reviewed. They do not agree.")}</p>
  </div>
</section>
<section>
  <div class="wrap office aboutpage annual">
    <div class="panel glance">
      <h2>About this report</h2>
      <dl class="facts">
        <div><dt>Period covered</dt><dd>{v("January 1 to December 21, 2026","January 1 to December 31, 2026")}</dd></div>
        <div><dt>Completed</dt><dd>December 22, 2026</dd></div>
        <div><dt>Prepared by</dt><dd><a href="office-public-information.html">Public Information</a></dd></div>
        <div><dt>Approved by</dt><dd>{v("C. Amory","C. Amory, who asked how it ends")}</dd></div>
      </dl>
    </div>
    <nav class="panel toc" aria-label="On this page">
      <h2>On this page</h2>
      <ul class="sidelist">{"".join(f'<li><a href="#{a}">{b}</a></li>' for a,b in toc)}</ul>
    </nav>
    <div class="office-main">
      <div class="panel memo message" id="message">
        <h2>{v("Message from the Director","Note from the Director")}</h2>
        <p>{v("I am pleased to report another year in which nothing of note occurred. The Department answered every report it received and kept every closed area closed.","The tables in this report do not add up. I have checked them three times. They are each off by one, and they were off by one last year.")}</p>
        <p>{v("I thank our personnel for work that most people will never hear about.","Please stop correcting them. I would like to see what happens if she is counted.")}</p>
        <p class="meta">Constance Amory, Director</p>
      </div>
      <h2 id="year">The year in review</h2>
      <ul class="rows">{"".join(f"<li><h3>{m}</h3><p>{v(p,c)}</p></li>" for m,p,c in MONTHS)}</ul>
      <p>{v(f"The Department issued {notices} public notices during the year. Those of general interest are listed under <a href='notices.html'>Notices</a>.",f"The Department issued {notices} public notices during the year. The ones that could be explained are listed under <a href='notices.html'>Internal alerts</a>.")}</p>{out}
      <h2 id="requests">Records requests</h2>
      <p>{v("The Department received 164 requests for records and responded to all of them. See <a href='records-requests.html'>Records Requests</a>.","The Department received 164 requests for records and denied 163. The last one is for a file on Edith Sorrel, in her handwriting. It has been with the Director since it arrived. See <a href='records-requests.html'>Records Requests</a>.")}</p>
    </div>
  </div>
</section>'''
