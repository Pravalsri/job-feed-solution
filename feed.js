// Same cleaning rules as jobfeed/feed.py, in JavaScript.
const CITY_ALIASES = { bangalore: "Bengaluru", gurgaon: "Gurugram", delhi: "New Delhi", "navi mumbai": "Mumbai" };

function titleCase(s) {
  return s.toLowerCase().replace(/(^|[^a-z])([a-z])/g, (m, a, b) => a + b.toUpperCase());
}
function normalizeCity(city) {
  const c = (city || "").trim().replace(/\s+/g, " ");
  return CITY_ALIASES[c.toLowerCase()] || titleCase(c);
}
function minYears(exp) {
  const e = (exp || "").toLowerCase();
  if (e.includes("fresher") || e.includes("intern")) return 0;
  const nums = e.match(/\d+/g);
  return nums ? Math.min(...nums.map(Number)) : null;
}
function isFresher(job) {
  const y = minYears(job.experience);
  return y !== null && y <= 1;
}
function dedupe(jobs) {
  const seen = new Set(), out = [];
  const k = (s) => (s || "").trim().replace(/\s+/g, " ").toLowerCase();
  for (const j of jobs) {
    const key = [k(j.company), k(j.title), k(normalizeCity(j.city))].join("|");
    if (!seen.has(key)) { seen.add(key); out.push(j); }
  }
  return out;
}
function search(jobs, { city = "", q = "", fresherOnly = true } = {}) {
  const cityQ = city.trim() ? normalizeCity(city) : null;
  const qq = q.trim().toLowerCase();
  return dedupe(jobs)
    .filter((j) => !fresherOnly || isFresher(j))
    .map((j) => ({ ...j, city: normalizeCity(j.city) }))
    .filter((j) => (!cityQ || j.city === cityQ) && (!qq || j.title.toLowerCase().includes(qq)))
    .sort((a, b) => (a.posted_on < b.posted_on ? 1 : a.posted_on > b.posted_on ? -1 : 0));
}
if (typeof module !== "undefined") module.exports = { normalizeCity, minYears, isFresher, dedupe, search };
