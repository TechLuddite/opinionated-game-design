const form = document.querySelector("form");
const input = form.querySelector("input");
const topic = form.querySelector("select");
const buttons = [...form.querySelectorAll("button")];
const reset = document.querySelector("#reset");
const count = document.querySelector("#count");
const normalise = value => value.normalize("NFKD").replace(/\p{M}/gu, "").toLowerCase()
  .replace(/[’']/g, "").replace(/[^\p{L}\p{N}]+/gu, " ").trim();
const entries = [...document.querySelectorAll(".tile")].map(link => ({
  link, text: normalise(link.textContent + " " + link.dataset.text)
}));
const params = new URLSearchParams(location.search);
let kind = params.get("kind") === "Troubleshooting" ? "Troubleshooting" : "Design";
input.value = params.get("q") || "";
function topics() {
  const names = entries.filter(e => e.link.dataset.kind === kind).map(e => e.link.dataset.topic);
  topic.replaceChildren(new Option("All topics", ""));
  for (const name of [...new Set(names)].sort()) topic.add(new Option(name, name));
  for (const b of buttons) b.setAttribute("aria-pressed", String(b.dataset.kind === kind));
}
function filter() {
  const words = normalise(input.value).split(/\s+/);
  let n = 0;
  for (const {link, text} of entries) {
    link.hidden = link.dataset.kind !== kind || (topic.value && link.dataset.topic !== topic.value)
      || !words.every(word => text.includes(word));
    if (!link.hidden) n++;
  }
  count.textContent = n ? n + (n === 1 ? " entry" : " entries") : "No matches in this collection. Try another term or switch collections.";
  reset.hidden = !input.value && !topic.value;
  const state = new URLSearchParams({kind});
  if (input.value) state.set("q", input.value);
  if (topic.value) state.set("topic", topic.value);
  if (location.protocol !== "file:") history.replaceState(null, "", "?" + state);
}
for (const button of buttons) button.onclick = () => {
  if (kind !== button.dataset.kind) {
    kind = button.dataset.kind;
    topics();
    filter();
  }
};
reset.onclick = () => { input.value = topic.value = ""; filter(); input.focus(); };
form.onsubmit = event => event.preventDefault();
input.oninput = topic.onchange = filter;
topics();
topic.value = params.get("topic") || "";
if (!topic.value) topic.selectedIndex = 0;
filter();
form.hidden = false;
