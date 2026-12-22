"""The hidden file on Edith (spoilers). Cleared view only. It is left out of the search index on purpose.
The trail: Reading Room (unreleased records), Office of the Director (Central records), Survey and Mapping (Release),
the compass tag (exhibit B), then searching for the reason on the tag. The last step is in runSearch() in script.js."""
FILE="file-74-007.html"
def pencil(t): return f"<span class='pencil'><span class='sr'>In pencil: </span>{t}</span>"
CLUES=dict(
 reading_room=pencil("Ask Central records what they are saving the space for."),
 central_records=pencil("The key is where I left it."),
 survey=pencil("They will ask why I went. I wrote it down when I signed for the compass."),
 compass=pencil("Those three words are still my answer. You could search for them."),
)
def page(v): return f'''
<section class="pagehead">
  <div class="wrap">
    <h1>{v("This record does not exist","File 74-007")}</h1>
    <p>{v("No record matches this address. The Department can neither confirm nor deny that such records exist.","This folder has no title. Nobody remembers taking it off the shelf.")}</p>
    <p class="pub"><a href="records.html">Return to the Reading Room</a></p>
  </div>
</section>
<section class="int">
  <div class="wrap hiddenfile">
    <h2>Contents</h2>
    <p>None. The folder held four pages. They were removed in 2014 and have not been returned. The paper clip is still here, and so is the card.</p>
    <h2 id="card">Sign-out card</h2>
    <table class="maptable" aria-labelledby="card">
      <thead><tr><th scope="col">Name</th><th scope="col">Signed out</th><th scope="col">Returned</th></tr></thead>
      <tbody>
        <tr><th scope="row">E. Sorrel</th><td>May 10, 1974</td><td>Soon</td></tr>
        <tr><th scope="row">C. Amory</th><td>2014</td><td>Not returned</td></tr>
        <tr class="bypencil"><th scope="row"><span class="sr">In pencil: </span>E. Sorrel</th><td><time id="today">Today</time></td><td>Not yet</td></tr>
      </tbody>
    </table>
    <p>{pencil("Thank you. I had been wondering what day it was.")}</p>
    <div class="panel memo">
      <h2>Note inside the cover</h2>
      <p>The last line was not on the card when this folder was checked. It was checked this morning.</p>
      <p>If you came here by following the notes, you have read them more carefully than we did. Please put the card back the way you found it. She will want it later.</p>
      <p>C. Amory</p>
    </div>
  </div>
</section>'''
