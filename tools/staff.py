"""The staff page. Everyone here is one of the 235 employees, so adding a person does not change any total.
STAFF: id, name (public, cleared), job, office slug, office name, joined, based at, then one answer to each question.
Answers are in the person's own words, so no pronouns are needed. EDITH appears in the cleared view only."""
from hiddenfile import pencil
QUESTIONS=["What I do","A typical day","Best part of the job","Advice for new colleagues"]
DIRECTORS=[
("Constance Amory","Director of the Department","director","I read every closure order myself. If you have a good idea, put it in writing and keep it short.","I have six chairs, and soon eight, and I know who each of them is for."),
("Ray Dufresne","Field Operations","field-operations","I started as a ranger, and I still carry the notebook. Good boots matter more than a good title.","I found a compass once, and it has pointed at my life ever since. I would pick it up again."),
("Harold Pruitt","Recovery and Collections","recovery-and-collections","Everything in our collection was important to somebody. We try to treat it that way.","I say good night to 419 doors. If one of them ever says it first, I will answer. It would be rude not to."),
("Walter Bexley","Survey and Mapping","survey-and-mapping","A map is a promise that somebody has been there before you.","I am looking after the post for a colleague. It has been thirty-five years. I have not moved her mug."),
("June Whitlock","Public Information","public-information","The best answer is one that nobody needs to ask about twice.","I have two telephones. I am paid to answer the first. I would answer the second for nothing."),
("Ruth Calloway","Visitor Services","visitor-services","I have been lost, and I know how good it feels when somebody is pleased to see you.","Somebody once walked a long way to bring me home, and then went back. I would like to be ready when it is her turn."),
("Owen Marsh","Facilities and Grounds","facilities-and-grounds","If the heating works, I have done my job. If you noticed the heating, I have not.","I have a key and no door. Most people have it the other way around."),
]
STAFF=[
dict(id="payroll",name="Marian Tate",job="Payroll clerk",slug="director",office="Office of the Director",joined="1999",based=("Headquarters","Headquarters, second floor. Third on Thursdays"),a=[
 ("I make sure that everyone is paid correctly and on time. I also keep leave records and answer questions about pay slips.","I pay 235 people. I print 236 pay slips. I stopped reporting the difference in 2003, when I was asked, kindly, what I would do if it were corrected."),
 ("The middle of the month is quiet. The last week is busy, when timesheets arrive from every site. I check each one by hand before the payments are made.","On the last Friday I put the pay slips in the tray by the stairs. By four o’clock they have all been collected. I have watched the tray. I have never seen the last one go, and I have only ever looked away to sneeze."),
 ("The numbers. There is nothing as satisfying as a column that adds up the first time.","In December the last pay slip came back with a note on it. It said that I had overpaid by one day. I checked. I had."),
 ("Hand in your timesheet on Friday morning, not Friday afternoon.","Do not round. Somebody notices."),
]),
dict(id="cold-ferry",name="Elias Kwan",job="Site observer",slug="field-operations",office="Field Operations",joined="2015",based=("Cold Ferry Wildlife Refuge, Alaska","A hut at Cold Ferry, Alaska, with twelve chairs"),a=[
 ("I look after the observer’s hut and keep a daily record of the weather and wildlife. I also greet visitors who come by boat.","I watch something that has not moved since 1951. If it moves, I am to write down the time. I have a pencil ready. It is still sharp."),
 ("I am up before sunrise to light the stove. I walk the boundary in the morning, write my report at noon and fix whatever the wind has broken.","At noon I check the ground for a shadow. There is none. I copy out the report, which was written before I was born, and sign it. In the evening I say good night to the object. Everybody does. It is in none of the instructions."),
 ("The view. On a clear morning you can see for sixty miles.","The letters. Each of us leaves one for the next. I have read them all, and I have started mine. So far it says that the stove sticks."),
 ("Bring good socks and something long to read.","Bring a chair. There are already twelve. You will understand by the spring."),
]),
dict(id="lantern-caves",name="Josie Ortega",job="Site crew, nights",slug="field-operations",office="Field Operations",joined="2016",based=("Lantern Caves, New Mexico","Lantern Caves, New Mexico. The left-hand chair"),a=[
 ("I look after the entrance to the lower level at night, so that the bats are not disturbed. I also check the lighting and the handrails.","I watch a line. It is three hundred feet of good rope with somebody on the other end. It has been tight for longer than I have been alive."),
 ("We work in pairs. We walk the upper galleries at the start of the shift, and after that it is mostly tea, crosswords and a check every hour.","Every hour we write one word: tight. In 2018 the person in the other chair was gone between one word and the next. I did not know what to do, so I kept writing. When I looked at the page in the morning, somebody had signed beside me all night."),
 ("I enjoy the quiet. It is a great place to catch up on reading.","I read aloud, as we all do. One night I stopped in the middle of a chapter, and there was a small tug on the line. It was not an emergency. It was a request."),
 ("Bring a sweater. It is 56 degrees in there all year.","If it pulls, answer once, gently. Then put the kettle on. I cannot tell you why that helps, but it does."),
]),
dict(id="harrow-basin",name=("Name withheld","Seven"),job="Site crew, perimeter",slug="field-operations",office="Field Operations",joined="2021",based=("Harrow Basin, Wyoming","The rim at Harrow Basin, Wyoming. No closer than 400 yards"),a=[
 ("I help to keep the closed area secure while maintenance is carried out. This crew prefers not to give names.","I listen for a number. We are called by numbers here as well, because names are not safe. I was given Seven. I have a real name, and it is in the truck."),
 ("We check the fence twice each shift, talk to anyone who has taken a wrong turn and keep the access road clear of snow.","At 3:00 a.m. it says one word. We write it down, and nobody speaks for a minute. Then somebody passes around the coffee, and we talk about anything that cannot be counted."),
 ("The stars. There is no other light for miles.","It is not a cruel voice. People expect me to say that it is. It sounds like somebody who has been asked to do something difficult and is trying to do it kindly."),
 ("Dress for ten degrees colder than the forecast.","When it reaches Seven, on March 2, I have asked to be on shift. I would like to know whether it pauses."),
]),
dict(id="storage",name="Bernard Oyelaran",job="Storage officer, nights",slug="recovery-and-collections",office="Recovery and Collections",joined="2008",based=("Secure storage","Secure storage. The address is known to me and not to my family"),a=[
 ("I inspect the storage rooms overnight and check that the temperature, humidity and locks are as they should be.","I walk between the rooms. I do not run. Each door has a small window, and I look in and count what is there. The answer should always be one."),
 ("There are two rounds each night. Between them I update the log and test the alarms. It is steady work, and I walk about eight miles.","On the first round they are all facing the wall. On the second round one or two are not. I turn them back. I say excuse me first. I have found that it makes them lighter."),
 ("The quiet pride of a corridor where everything is in order.","There is a music box that plays when somebody on the staff is having a hard week. It has never been wound. I leave the corridor light on for it, and nobody has written me up."),
 ("Wear soft shoes and sign the log in full.","If something asks to be let out, say that you will pass it on. Then do pass it on. They know if you have not."),
]),
dict(id="surveyor",name="Priya Nair",job="Field surveyor",slug="survey-and-mapping",office="Survey and Mapping",joined="2017",based=("Headquarters and field sites","Wherever my partner has already been"),a=[
 ("I measure trails, boundaries and elevation for new maps. Surveyors always work in pairs, which is safer and much better company.","There are eleven field surveyors, and we work in pairs. People do the arithmetic and then look at me. I have a partner. She has been doing this since 1951."),
 ("We are outdoors by seven. One of us measures and the other records. In winter we check old field notes and prepare for the next season.","I arrive, and the first stake is already in. The notebook is open at the right page, and the pencil is warm. I measure once. When I read the figure aloud, I sometimes hear a small, approving sort of silence."),
 ("Standing somewhere that has never been properly mapped before.","I slipped in October, on wet rock. The rope caught me. I had not tied one on. It was a beautiful knot."),
 ("Check your equipment the night before, and trust your partner.","Do not worry if she walks ahead of you. Worry if she stops."),
]),
dict(id="inspector",name="Tom Hadley",job="Trail inspector",slug="survey-and-mapping",office="Survey and Mapping",joined="2012",based=("Eastern field sites","Eastern field sites. Back since October 22, or October 20"),a=[
 ("I walk trails and check that signs, distances and maps are correct. I cover about six hundred miles a year.","I walk trails to see whether they are still the same length. I am good at it. I had never been late back until October, and I would like it noted that I still have not been."),
 ("I start early, take a photograph at every junction and write up my notes in the afternoon. I am usually home for dinner.","I set out at eight, walked for four hours and came back for lunch. Everybody was standing in the parking lot. My sandwich was still cold. They told me that it was Thursday, and I have chosen to believe them."),
 ("Meeting people on the trail. Most of them are having the best day of their week.","I met one hiker eleven times. I have been thinking about it, and I believe that it was the same good afternoon each time. It was a very good one. I would have stayed in it too."),
 ("Always tell somebody when you expect to be back.","Always tell somebody when you expect to be back, and include the date."),
]),
dict(id="caller",name="Denise Fowler",job="Inquiries officer",slug="public-information",office="Public Information",joined="2012",based=("Headquarters","Headquarters. The desk nearest the second telephone"),a=[
 ("I answer questions from the public about closures, wildlife and things that they have seen. I was once a caller myself.","I called in May 2012 to ask about a light. They were testing explanations that week. Four hundred and ninety-nine people were given a dull one. I was told the truth. I asked eleven questions, and then I asked whether they were hiring."),
 ("I take about fifteen calls in a day. Most are simple, and some are very funny. I write to anyone whose question needs a longer answer.","I talk about drainage in a pleasant voice. Now and then there is a caller who goes quiet instead of going away. I know that silence. I put a small mark beside the name, and somebody calls them back in a year."),
 ("Hearing a worried person become a calm one.","Others here worked it out for themselves. I am the only one who was simply told. It took nine minutes. I slept better that night than I had in years. I mention this at every meeting."),
 ("Listen first. People will usually tell you what they need.","The twelfth question was whether any of you were lonely. I did not ask it at the time. You may ask me."),
]),
dict(id="visitor-care",name="Samuel Reyes",job="Visitor care officer",slug="visitor-services",office="Visitor Services",joined="2014",based=("Headquarters, from January 4","The waiting room. It is just past the stairs"),a=[
 ("I help visitors who have been delayed or separated from their group. I make calls, find coats and arrange rides home.","I sit with people. That is the whole job. There is a form, but I fill it in afterward, and I leave out most of it."),
 ("No two days are alike. I might be looking for a lost bag in the morning and helping a family to meet up in the afternoon.","I open the waiting room at eight, wind the clock and turn the cushions. Then I sit down for a few minutes in one of the chairs, so that the room does not feel as though it is waiting."),
 ("The moment when somebody sees the person they were looking for.","A man came back in 2019 from a walk that he had started in 1987. He asked whether he had missed anything. I said that it depended what he liked. We had soup. He sends me a postcard every month."),
 ("Keep tissues, a phone charger and a clean blanket within reach.","Never say “at last”. They do not know that it has been long. Say “there you are”."),
]),
dict(id="supplies",name="Gwen Abbott",job="Supply driver",slug="facilities-and-grounds",office="Facilities and Grounds",joined="2005",based=("Headquarters and field sites","The truck"),a=[
 ("I deliver furniture, tools and supplies to field sites. If a site has a chair, a lamp or a kettle, I probably carried it in.","I drive the list. It is printed when I leave. By the time I stop for gas, there is something else at the bottom, in pencil. Last month it was one ladder, long. Nobody has asked for it yet."),
 ("I load the truck in the evening and leave before the traffic. A long trip takes three weeks and covers most of the western states.","I keep the radio low and the passenger seat clear. I could not tell you when I started doing that. The seat belt light goes off by itself somewhere around the second day."),
 ("Everyone is pleased to see the supply truck.","Every site puts the kettle on when they hear me coming. I have had tea in all of the strangest places in this country, and people are the same in every one. They ask how the others are."),
 ("Check your load twice, and always carry spare fuses.","If it is on the list in pencil, buy the good one."),
]),
]
EDITH=dict(id="edith-sorrel",joined="1951",a=[
 "Surveying.",
 "I could not say how many there have been. I begin when the tea arrives.",
 "The company. Two people sit with me at all times, and most of them read very well. Please tell Josie that I would like to know how it ends.",
 "Measure once. Tie it properly. Do not wait up, but leave the light on.",
])
def page(v):
    same=lambda x:x if isinstance(x,str) else x[0] if x[0]==x[1] else v(*x)
    out=""; toc=""
    for s in STAFF:
        assert len(s["a"])==len(QUESTIONS)
        toc+=f'<li><a href="#{s["id"]}">{same(s["name"])}</a><br><span class="meta">{s["job"]}</span></li>'
        out+=f'''
      <article class="letter profile" id="{s["id"]}">
        <h2>{same(s["name"])}</h2>
        <dl class="facts">
          <div><dt>Position</dt><dd>{s["job"]}</dd></div>
          <div><dt>Office</dt><dd><a href="office-{s["slug"]}.html">{s["office"]}</a></dd></div>
          <div><dt>Joined</dt><dd>{s["joined"]}</dd></div>
          <div><dt>Based at</dt><dd>{same(s["based"])}</dd></div>
        </dl>
        {" ".join(f"<h3>{q}</h3> <p>{v(*a)}</p>" for q,a in zip(QUESTIONS,s["a"]))}
      </article>'''
    out+=f'''
      <article class="letter profile int" id="{EDITH["id"]}">
        <h2>Edith Sorrel</h2>
        <dl class="facts">
          <div><dt>Position</dt><dd>Director, Survey and Mapping</dd></div>
          <div><dt>Office</dt><dd><a href="office-survey-and-mapping.html">Survey and Mapping</a></dd></div>
          <div><dt>Joined</dt><dd>{EDITH["joined"]}</dd></div>
          <div><dt>Based at</dt><dd>Currently in the field</dd></div>
        </dl>
        {" ".join(f"<h3>{q}</h3> <p>{pencil(a)}</p>" for q,a in zip(QUESTIONS,EDITH["a"]))}
        <div class="panel memo"><h3>Note from Public Information</h3><p>We sent ten forms and received eleven. We have printed what we were given. J. Whitlock.</p></div>
      </article>'''
    toc+=f'<li class="int"><a href="#{EDITH["id"]}">Edith Sorrel</a><br><span class="meta">Currently in the field</span></li>'
    return f'''
<section class="pagehead casehead">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li><a href="about.html">About the Department</a></li><li aria-current="page">Meet our staff</li></ol></nav>
    <h1>Meet our staff</h1>
    <p>{v("The people who look after public land, answer your questions and keep the lights on.","The people who stand at the gates, hold the line and keep the lights on. They were asked to be honest this time.")}</p>
  </div>
</section>
<section>
  <div class="wrap office aboutpage annual">
    <div class="panel glance">
      <h2>About this page</h2>
      <dl class="facts">
        <div><dt>Employees</dt><dd>{v("235","235, plus one")}</dd></div>
        <div><dt>Profiles</dt><dd>{v(str(len(STAFF)),str(len(STAFF)+1))}</dd></div>
        <div><dt>Photographs</dt><dd>{v("Being updated","Withheld. See below")}</dd></div>
        <div><dt>Prepared by</dt><dd><a href="office-public-information.html">Public Information</a></dd></div>
      </dl>
    </div>
    <nav class="panel toc" aria-label="On this page">
      <h2>On this page</h2>
      <ul class="sidelist"><li><a href="#directors">Directors</a></li>{toc}</ul>
    </nav>
    <div class="office-main">
      <p>{v("The Department has 235 employees across the country. Some work at headquarters, but most spend their days outdoors, at gates, on trails and in small huts a long way from the nearest town. We asked ten of them to tell you about their work in their own words.","Each person was sent the same four questions twice. The first set of answers was for the public. The second was for us. Nobody was given a word limit, and nobody needed one.")}</p>
      <p>{v("Staff photographs are being updated and will be added when they are ready.","A group photograph was taken in the parking lot in September, and it is a good one. Everybody is smiling. There is one more person in it than there were in the parking lot, at the back, slightly out of focus, holding a lamp. It hangs in the Director’s office.")}</p>
      <h2 id="directors">Directors</h2>
      <ul class="rows">{"".join(f'<li><div><h3><a href="office-{s}.html">{n}</a></h3><p class="meta">{t}</p></div><p>{v(p,c)}</p></li>' for n,t,s,p,c in DIRECTORS)}</ul>{out}
      <p>{v("Vacancies are filled from within the federal service. Applications are not accepted at this time.","If you have read this far and were not surprised, stay where you are. Somebody will be in touch.")}</p>
    </div>
  </div>
</section>'''
