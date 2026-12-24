"""The 2026 annual report. Every public table must add up. Every cleared table must not,
and the note under it says why. The checks at the bottom of tables() enforce both."""
import annualtext as X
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
      ("One explanation is issued for each report.","The explanations add up to 1,205. One was issued before the report that it explains, which has not arrived yet.")),
    ("collections","Objects in secure storage","Objects",[
      ("In storage on January 1",412,412),("Recovered during the year",7,7),("Returned to owners",0,0)],(419,420),
      ("Counted by hand on December 21.","The count found 420. The extra object has a number, a label and its own room. It was not recovered by us.")),
    ("spending","Spending by activity (percent)","Share",[
      ("Fencing and signs",31,31),("Road and trail maintenance",24,24),("Secure storage",19,19),("Surveys and maps",14,14),("Public information",8,8),("Administration",4,4),("Survey line and pencils",None,1)],(100,100),
      ("Figures are rounded.","The activities add up to 101. The last item is requested each year in the same handwriting, and has always been approved.")),
    ]
    for i,_,_,rows,(p,c),_ in T:
        assert sum(r[1] or 0 for r in rows)==p,(i,"public table must add up")
        assert sum(r[2] for r in rows)!=c,(i,"cleared table must not add up")
    return T
def page(v,notices):
    same=lambda p,c:p if p==c else v(p,c)
    T=tables(); out=""
    paras=lambda L:" ".join(f"<p>{v(*x)}</p>" for x in L)
    rows3=lambda L:'<ul class="rows">'+"".join(f"<li><h3>{a}</h3><p>{v(p,c)}</p></li>" for a,p,c in L)+"</ul>"
    label=lambda a:f'{a} <span class="rowtext">{v(*X.ROWS[a])}</span>'
    find=lambda L,ids:next(r for r in L if r[0]==ids)
    assert len(X.RECOVERED)==find(find(T,"collections")[3],"Recovered during the year")[1]
    last={a:(x,y) for a,x,y in X.COMPARE}
    assert last["Objects in storage"]==(num(find(find(T,"collections")[3],"In storage on January 1")[1]),num(find(T,"collections")[4][0]))
    assert last["Employees"][1]==num(find(T,"staff")[4][0]) and last["Reports received"][1]==num(find(T,"reports")[4][0]) and last["Public notices"][1]==str(notices)
    recovered='<ul class="rows">'+"".join(f'<li><div><h3>{n}</h3><p class="meta">{m}, {s}</p></div><p>{v(p,c)}</p></li>' for m,s,n,p,c in X.RECOVERED)+'<li class="int"><div><h3>{2}</h3><p class="meta">{0}. {1}</p></div><p>{4}</p></li></ul>'.format(*X.EXTRA)
    after=dict(collections=f'''
      <h2 id="recovered">Objects recovered in 2026</h2>
      <p>{v("The retrieval team collected seven objects during the year. Each was cleaned, photographed and given a catalog number before being placed in storage.","The retrieval team collected seven objects. Each has been given a room and turned to face the wall, and only the piano has complained.")}</p>
      {recovered}''')
    for i,t,col,rows,(p,c),note in T:
        body="".join(f'<tr class="int"><th scope="row">{label(a)}</th><td>{num(y)}</td></tr>' if x is None else f'<tr><th scope="row">{label(a)}</th><td>{same(num(x),num(y))}</td></tr>' for a,x,y in rows)
        out+=f'''
      <h2 id="{i}">{t}</h2>
      {paras(X.INTRO[i])}
      <table>
        <thead><tr><th scope="col">Category</th><th scope="col">{col}</th></tr></thead>
        <tbody>{body}</tbody>
        <tfoot><tr><th scope="row">Total</th><td>{same(num(p),num(c))}</td></tr></tfoot>
      </table>
      <p class="meta tablenote">{v("Note: "+note[0],"Note: "+note[1])}</p>{after.get(i,"")}'''
    toc=[("message","Message from the Director"),("year","The year in review"),("goals","Goals for 2026")]
    for i,n,*_ in T: toc+=[(i,n.replace(" (percent)",""))]+([("recovered","Objects recovered in 2026")] if i=="collections" else [])
    toc+=[("requests","Records requests"),("compare","Compared with 2025"),("ahead","The year ahead"),("method","How the figures are prepared")]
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
        <div><dt>Period covered</dt><dd>{v("January 1 to December 24, 2026","January 1 to December 31, 2026")}</dd></div>
        <div><dt>Completed</dt><dd>December 24, 2026</dd></div>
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
        {paras(X.MESSAGE)}
        <p class="meta">Constance Amory, Director</p>
      </div>
      <h2 id="year">The year in review</h2>
      <p>{v("Select a month to read more.","Select a month to read what happened.")}</p>
      <div class="folded">{"".join(f'''
        <details class="doc"><summary><span class="year month">{a}</span> <b>{v(*h)}</b></summary><div><p>{v(p,c)}</p></div></details>''' for (a,p,c),h in zip(X.MONTHS,X.MONTH_TITLES,strict=True))}
      </div>
      <p>{v(f"The Department issued {notices} public notices during the year. Those of general interest are listed under <a href='notices.html'>Notices</a>.",f"The Department issued {notices} public notices during the year. The ones that could be explained are listed under <a href='notices.html'>Internal alerts</a>.")}</p>
      <h2 id="goals">Goals for 2026</h2>
      <p>{v("The Department sets goals at the start of each year and reports on them here. Four of the five goals for 2026 were met.","Goals are set in January, before it is clear what kind of year it is going to be.")}</p>
      <ul class="rows">{"".join(f'<li><div><h3>{g}</h3><p class="meta">{same(*r)}</p></div><p>{v(*d)}</p></li>' for g,r,d in X.GOALS)}</ul>{out}
      <h2 id="requests">Records requests</h2>
      {paras(X.REQUESTS)}
      <h2 id="compare">Compared with 2025</h2>
      <p>{v(*X.COMPARE_TEXT)}</p>
      <table class="compare">
        <thead><tr><th scope="col">Category</th><th scope="col">2025</th><th scope="col">2026</th></tr></thead>
        <tbody>{"".join(f'<tr><th scope="row">{a}</th><td>{x}</td><td>{y}</td></tr>' for a,x,y in X.COMPARE)}</tbody>
      </table>
      <p class="meta tablenote">{v(*X.COMPARE_NOTE)}</p>
      <h2 id="ahead">The year ahead</h2>
      {rows3(X.AHEAD)}
      <p>{v(*X.AHEAD_NOTE)}</p>
      <h2 id="method">How the figures are prepared</h2>
      {rows3(X.METHOD)}
    </div>
  </div>
</section>'''
