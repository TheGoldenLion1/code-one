// Public / cleared view. The choice is remembered on this device only.
const root = document.documentElement;
const viewButton = document.querySelector(".view");
function setView(cleared) {
  if (cleared) root.dataset.view = "cleared"; else delete root.dataset.view;
  try { localStorage.setItem("doa-view", cleared ? "cleared" : "public"); } catch {}
}
setView(root.dataset.view === "cleared");
viewButton.addEventListener("click", () => {
  setView(root.dataset.view !== "cleared");
  filterRecords();
});

// Records: search and filter. Only searches text visible in the current view.
const search = document.querySelector("#q");
const kind = document.querySelector("#kind");
function filterRecords() {
  if (!search) return;
  const hidden = root.dataset.view === "cleared" ? ".pub" : ".int, .bar";
  const term = search.value.trim().toLowerCase();
  let shown = 0;
  for (const doc of document.querySelectorAll(".doc")) {
    const copy = doc.cloneNode(true);
    copy.querySelectorAll(hidden).forEach(el => el.remove());
    const match = (!kind.value || doc.dataset.kind === kind.value) &&
      copy.textContent.toLowerCase().includes(term);
    doc.hidden = !match;
    if (match) shown++;
  }
  document.querySelector("#count").textContent = shown
    ? `Showing ${shown} ${shown === 1 ? "record" : "records"}`
    : "No matching records found. The Department can neither confirm nor deny that such records exist.";
}
search?.addEventListener("input", filterRecords);
kind?.addEventListener("change", filterRecords);
filterRecords();

// Report form: everything happens in the page; nothing is sent or stored.
const findings = {
  light: ["Observation consistent with the planet Venus.", "Possible aperture. Witness must not return to the area after dark."],
  sound: ["Observation consistent with wind passing through rock formations.", "Consistent with the 1962 recording. Field Operations to respond."],
  object: ["Observation consistent with discarded mining equipment.", "Recovery team dispatched. The object must not be photographed more than once."],
  animal: ["Observation consistent with a bison.", "Not a bison. Bison do not wait for a person to finish speaking."],
  time: ["Observation consistent with mild dehydration. Visitors are advised to carry water.", "Temporal displacement. Confirm the year in which the witness arrived."]
};
const form = document.querySelector("#report");
form?.addEventListener("submit", event => {
  event.preventDefault();
  const data = new FormData(form);
  const seen = data.getAll("seen");
  const error = document.querySelector("#error");
  error.hidden = seen.length > 0;
  if (!seen.length) { form.querySelector("[name=seen]").focus(); return; }
  document.querySelector("#case").textContent =
    `DOA-${new Date().getFullYear()}-${Math.floor(10000 + Math.random() * 90000)}`;
  document.querySelector("#where").textContent = data.get("place");
  const list = document.querySelector("#findings");
  list.replaceChildren(...seen.map(key => {
    const li = document.createElement("li");
    ["pub", "int"].forEach((name, i) => {
      const span = document.createElement("span");
      span.className = name;
      span.textContent = findings[key][i];
      li.append(span);
    });
    return li;
  }));
  const result = document.querySelector("#result");
  result.hidden = false;
  result.focus();
});

// Open a record when it is linked to directly.
function openLinked() {
  const target = document.getElementById(location.hash.slice(1));
  if (target?.matches(".doc")) { target.open = true; target.scrollIntoView(); }
}
addEventListener("hashchange", openLinked);
openLinked();

// Map page. Each pair is [public text, cleared text].
const mapSites = {
  harrow: {
    title: "Harrow Basin", state: "Wyoming", file: "case-harrow-basin.html",
    status: ["Closed until further notice", "Active containment. Reopened March 9."],
    desc: ["This area is closed for scheduled trail maintenance. Visitors may observe temporary fencing and low-level equipment noise.",
      "No equipment is present. The hum rises in pitch when personnel approach. Maintain a distance of 400 yards."]
  },
  lantern: {
    title: "Lantern Caves", state: "New Mexico", file: "case-lantern-caves.html",
    status: ["Lower level closed", "Active containment. One person unaccounted for."],
    desc: ["The lower level is closed for the bat roosting season. The upper galleries remain open for guided tours.",
      "The lower level is eleven feet deeper than recorded in the 1974 survey. Measuring equipment is prohibited."]
  },
  "cold-ferry": {
    title: "Cold Ferry Wildlife Refuge", state: "Alaska", file: "case-cold-ferry.html",
    status: ["Closed to aircraft", "Active containment. Object still in place."],
    desc: ["This airspace is restricted to protect nesting birds. Pilots must observe the posted flight ceiling.",
      "A dark metal sphere has remained stationary at 900 feet since 1951. It casts no shadow. Birds avoid the area."]
  },
  "saint-orrin": {
    title: "Saint Orrin Overlook", state: "Utah", file: "case-saint-orrin.html",
    status: ["Open, daylight only", "Restricted. Annual check-ins continue."],
    desc: ["The ground is uneven and unlit after sunset. Visitors must return to their vehicles by dusk.",
      "After sunset, the overlook faces a different valley. Personnel must count their party before departure."]
  },
  lakebed: {
    title: "Dry lakebed", state: "Nevada", file: "case-lakebed-compass.html", clearedOnly: true,
    status: ["", "Recovery site. Item 88-014 contained."],
    desc: ["", "A compass signed out by Edith Sorrel in 1974 was recovered here in 1988. It points to the last person to hold it."]
  }
};
let mapChoice = "harrow";
function selectMapSite(id) {
  const title = document.querySelector("#map-title");
  if (!title) return;
  if (mapSites[id].clearedOnly && root.dataset.view !== "cleared") id = "harrow";
  mapChoice = id;
  const site = mapSites[id];
  const both = ([pub, int]) => `<span class="pub">${pub}</span><span class="int"> ${int}</span>`;
  document.querySelectorAll("[data-site]").forEach(el =>
    el.setAttribute("aria-pressed", String(el.dataset.site === id)));
  title.textContent = site.title;
  document.querySelector("#map-state").textContent = site.state;
  document.querySelector("#map-status").innerHTML = both(site.status);
  document.querySelector("#map-desc").innerHTML = both(site.desc);
  document.querySelector("#map-link").innerHTML = `<a class="button" href="${site.file}">Open the case file</a>`;
}
document.querySelectorAll("[data-site]").forEach(el => {
  el.addEventListener("click", () => selectMapSite(el.dataset.site));
  if (el.tagName !== "BUTTON") el.addEventListener("keydown", event => {
    if (event.key !== "Enter" && event.key !== " ") return;
    event.preventDefault();
    selectMapSite(el.dataset.site);
  });
});
viewButton.addEventListener("click", () => selectMapSite(mapChoice));
selectMapSite(mapChoice);

// Small-screen menu. Without JavaScript the links are always shown (the "js" class is set in <head>).
const menuButton = document.querySelector(".menu");
function setMenu(open) {
  menuButton.setAttribute("aria-expanded", String(open));
  root.classList.toggle("menu-open", open);
}
menuButton.addEventListener("click", () => setMenu(menuButton.getAttribute("aria-expanded") !== "true"));
document.querySelector("#menu-links").addEventListener("click", () => setMenu(false));
document.addEventListener("keydown", event => {
  if (event.key === "Escape" && root.classList.contains("menu-open")) { setMenu(false); menuButton.focus(); }
});

// Site search. search.html loads search-index.js, which holds the text of every page.
// Only the text for the current view is searched, so public results reveal nothing.
const siteInput = document.querySelector("#site-q");
function runSearch(query) {
  const list = document.querySelector("#search-results");
  if (list) root.classList.add("show-search");
  if (!list || typeof searchIndex === "undefined") return;
  const count = document.querySelector("#search-count");
  const terms = query.toLowerCase().split(/\s+/).filter(Boolean);
  list.replaceChildren();
  list.dataset.query = query;
  if (!terms.length) {
    count.textContent = "Enter a name, place, office or case number in the search box.";
    return;
  }
  const view = root.dataset.view === "cleared" ? "int" : "pub";
  const hits = searchIndex.map(page => {
    const head = `${page.title} ${page.kind}`.toLowerCase();
    const body = `${page[view]} ${page[view + "Facts"]}`.toLowerCase();
    if (!terms.every(term => head.includes(term) || body.includes(term))) return null;
    const score = terms.reduce((sum, term) =>
      sum + (head.includes(term) ? 20 : 0) + Math.min(body.split(term).length - 1, 5), page.kind === "Page" ? 0 : 5);
    return { page, score };
  }).filter(Boolean).sort((a, b) => b.score - a.score);
  count.textContent = hits.length
    ? `${hits.length} ${hits.length === 1 ? "result" : "results"} for “${query.trim()}”`
    : `No results for “${query.trim()}”. The Department can neither confirm nor deny that such records exist.`;
  for (const { page } of hits) {
    const item = document.createElement("li");
    const link = document.createElement("a");
    link.href = page.url;
    link.textContent = page.title;
    const kind = document.createElement("p");
    kind.className = "meta";
    kind.textContent = page.kind;
    item.append(link, kind, excerpt(page[view], terms));
    list.append(item);
  }
}
// The query goes after a # so that it stays in the browser and is never sent to the server.
document.querySelector(".sitesearch").addEventListener("submit", event => {
  event.preventDefault();
  location.href = "search.html#q=" + encodeURIComponent(siteInput.value);
});
// A short passage around the first match, with matches marked.
function excerpt(text, terms) {
  const lower = text.toLowerCase();
  const found = terms.map(term => lower.indexOf(term)).filter(at => at >= 0);
  const at = found.length ? Math.min(...found) : 0;
  let start = Math.max(0, text.lastIndexOf(". ", at) + 1);
  if (at - start > 120) start = text.indexOf(" ", at - 60);
  if (start) start++;
  let end = Math.min(text.length, start + 190);
  if (end < text.length) end = text.lastIndexOf(" ", end);
  const passage = (start ? "… " : "") + text.slice(start, end) + (end < text.length ? " …" : "");
  const safe = terms.map(term => term.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
  const p = document.createElement("p");
  passage.split(new RegExp(`(${safe.join("|")})`, "gi")).forEach((part, i) => {
    if (i % 2 === 0) { p.append(part); return; }
    const mark = document.createElement("mark");
    mark.textContent = part;
    p.append(mark);
  });
  return p;
}
if (document.querySelector("#search-results")) {
  const readQuery = () => {
    const query = new URLSearchParams(location.hash.slice(1)).get("q") ||
      new URLSearchParams(location.search).get("q") || "";
    if (query) siteInput.value = query;
    runSearch(query);
  };
  readQuery();
  addEventListener("hashchange", readQuery);
  viewButton.addEventListener("click", () =>
    runSearch(document.querySelector("#search-results").dataset.query || ""));
}

// "View the complete copy" on public case files switches to the cleared view.
document.querySelectorAll(".clearlink").forEach(button => button.addEventListener("click", () => {
  viewButton.click();
  viewButton.focus();
  scrollTo(0, 0);
}));
