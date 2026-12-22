"""The full-length sections of a case file. All are optional: a case without an entry keeps the short layout.
Text is (public, cleared). R("...") is hidden by a redaction bar in the public view.
readings: table of (label, public, cleared); public None means cleared view only. since: what happened afterward. rules: (public title, text, cleared title, text)."""
def detail(v,R): return {
"lantern-caves":dict(
 told="Survey crews recorded different depths for the lower level on three separate days. The survey line and a steel tape were both tested and found to be accurate. The inconsistent results were attributed to measurement error caused by loose rock and poor footing.</p><p>As a precaution, the survey was discontinued and the lower level was closed. It remains closed all year to protect roosting bats. The upper galleries are not affected and are open to visitors in summer.",
 found="The lower level deepened by seven feet in five days, and only while it was being measured. On the evening of May 10, Chief Surveyor Edith Sorrel went down alone to take one last reading. She did not return.</p><p>Her line is still tied at the entrance. It is still tight. The Department has not measured the lower level since that night. It has grown by eleven feet.",
 background=[
  ("Lantern Caves is a natural limestone cave in southern New Mexico. It has two parts: the upper galleries, which are wide and mostly level, and the lower level, which is reached by a single vertical shaft. The cave has been open to visitors since 1938.",
   "Lantern Caves is a limestone cave with two parts. The upper galleries are ordinary. The lower level is reached by a single shaft. Early visitors named the cave for a light they saw at the bottom. No lantern had been left there."),
  ("In 1968, a survey recorded the lower level at 212 feet. In May 1974, a team of five returned to confirm that figure before new handrails and lighting were installed. The work was expected to take three days.",
   "The 1974 survey was routine. A team of five was sent to confirm a number so that handrails could be ordered. The handrails were delivered on May 14. They are still in the parking lot."),
 ],
 readings_title=("Recorded depth of the lower level","Every known reading"),
 readings=[
  ("1968 survey","212 feet","212 feet"),
  ("May 6, 1974","212 feet","212 feet"),
  ("May 8, 1974","Withheld","216 feet"),
  ("May 9, 1974","Not measured","Not measured. No change"),
  ("May 10, 1974, 2:00 p.m.","Withheld","219 feet"),
  ("May 10, 1974, night",None,"One reading. Not handed in"),
  ("May 30, 2026",None,"230 feet, by phone app"),
 ],
 readings_note=("Note: Withheld readings were affected by measurement error and should not be used for planning.","Note: The depth changes only when somebody measures it. The Department stopped in 1974."),
 time=[
  ("Monday, May 6","The survey team arrives at 9:00 a.m. and sets up at the main entrance. The lower level is measured with a weighted line and recorded at 212 feet. The figure matches the 1968 survey, and work proceeds as planned."),
  ("Wednesday, May 8",f'A second measurement is taken to confirm the first. The result is {R("216 feet, using the same line")}. The line is checked against a steel tape and found to be accurate. The team repeats its safety checks and stops work for the day.'),
  ("Thursday, May 9",f'No measurements are taken. The team places painted markers on the cave floor and observes them for six hours. The markers {R("do not move. The depth changes only when someone measures it")}. Weather at the surface is clear and dry.'),
  ("Friday, May 10, 2:00 p.m.",f'A final measurement gives {R("219 feet")}. The deputy director calls off the survey, and all personnel are ordered to the surface. Equipment is counted and returned to the truck.'),
  ("Friday, May 10, 9:30 p.m.",f'{R("E. Sorrel signs out a line and her compass, giving the reason as one last reading. Neither is signed back in. The clerk offers to wait up. She says there is no need")}.'),
  ("Saturday, May 11",f'{R("Her line is found tied at the entrance. It is pulled tight and runs down out of sight. Her coat is folded beside it")}. A search begins at 6:20 a.m. and continues for eleven days with support from local volunteers.'),
  ("May 20","The lower level is closed for the bat roosting season. A temporary fence is replaced by a locked steel gate. The closure has been renewed every year since."),
 ],
 statement_title=("Statement of the deputy director","Statement of Thomas Akana, May 22, 1974"),
 statement=[
  ("Thomas Akana, Deputy Director of Field Operations, confirmed that all equipment was tested before and after the survey and that the correct procedures were followed.","We found the knot first. It was hers, and it was tied properly. Edith did not rush a knot in her life."),
  ("The full statement has been withheld to protect personal privacy.","I put my hand on the line. It was tight, the way it is when somebody is on it. I gave it one pull, so that she would know we were there. It pulled back, once."),
  ("","I have been asked to take that last part out. I have read it again, and I am leaving it in."),
 ],
 since_title=("Site history since 1974","Site record since 1974"),
 since=[
  ("1974","A steel gate is installed at the top of the shaft. Crews begin inspecting the entrance every day.","A gate is installed. It has a gap at the bottom, the width of one line. Two people are assigned to watch until she comes back up."),
  ("1988","The upper galleries receive new lighting and handrails, and guided tours resume.","Her compass is found in Nevada. The watch is told that evening. The line moves for the first time, by about an inch, and is still again."),
  ("1991","Field notes from the 1974 survey are copied by hand and added to the archive, where they are available to other agencies.","Three pages of her notes are found, dated after May 10, 1974. One of them describes the gate. The gate was not there when she went down."),
  ("2014","Survey records are reviewed by the Office of the Director as part of a wider review of historical files. The closure is renewed.","Director Amory visits alone in her first month. She asks the watch to wait by the road. The log for that hour is in her handwriting. It says: tight."),
  ("2018","The tour schedule is reduced because of staffing. Daily inspections of the entrance continue without interruption.","One of the two people on watch vanishes in the middle of a sentence. The log for that night still has two signatures. The line stays tight."),
  ("2026","Summer tours run from June 15 to September 7. Measuring devices are no longer permitted. See <a href=\"notices.html#n-2026-08\">notice 2026-08</a>.","On May 30, a visitor aims a measuring app at the shaft. The lower level deepens by four inches before the phone is taken away. The last reading shows a second figure, standing at the bottom. See <a href=\"notices.html#n-2026-08\">alert 2026-08</a>."),
 ],
 rules_title=("Visiting Lantern Caves","Instructions for the watch"),
 rules=[
  ("Guided tours","Tours of the upper galleries are offered in summer, in groups of up to twelve. They last about one hour and follow a lit path with handrails. Visitors should wear sturdy shoes and bring a warm layer.",
   "The watch","Two people, day and night, in shifts of eight hours. One watches the line. The other watches the first. Write down what the line is doing every hour, even if it is the same."),
  ("Measuring devices","Tape measures, laser devices and measuring apps are not permitted, because they disturb roosting bats. Personnel may ask visitors to leave these items in their vehicles.",
   "The line","Do not pull on it, tie anything to it or call down the shaft. If it is pulled from below, write down the time. Do not guess what she means by it."),
  ("The lower level","The lower level is closed all year. Please do not climb the gate or lean over the shaft. The closure is reviewed every spring.",
   "If the line goes slack","This has not happened. If it does, do not pull it up. Unlock the gate, switch on the light and put the kettle on."),
 ]),
}
def rows(items): return "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a,b in items)
def background(d,v): return "" if "background" not in d else '\n    <h2>Background</h2>\n    '+" ".join(f"<p>{v(p,i)}</p>" for p,i in d["background"])
def readings(d,v):
    if "readings" not in d: return ""
    b="".join(f'<tr class="int"><th scope="row">{a}</th><td>{i}</td></tr>' if p is None else f'<tr><th scope="row">{a}</th><td>{p if p==i else v(p,i)}</td></tr>' for a,p,i in d["readings"])
    return f'\n    <h2>{v(*d["readings_title"])}</h2>\n    <table><thead><tr><th scope="col">Date</th><th scope="col">Depth</th></tr></thead><tbody>{b}</tbody></table>\n    <p class="meta tablenote">{v(*d["readings_note"])}</p>'
def statement(d,v):
    if "statement" not in d: return ""
    p=" ".join(f"<p>{v(a,b)}</p>" if a else f'<p class="int">{b}</p>' for a,b in d["statement"])
    return f'\n    <div class="panel memo message"><h2>{v(*d["statement_title"])}</h2>{p}</div>'
def since(d,v): return "" if "since" not in d else f'\n    <h2>{v(*d["since_title"])}</h2>\n    <ul class="rows">{rows((y,v(p,i)) for y,p,i in d["since"])}</ul>'
def rules(d,v): return "" if "rules" not in d else f'\n    <h2>{v(*d["rules_title"])}</h2>\n    <ul class="rows">{rows((v(a,c),v(b,e)) for a,b,c,e in d["rules"])}</ul>'
