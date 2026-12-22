/* Filters of the gallery and the accuracy table, and the link between port table and drawing. The filters
   live in the address, so a filtered page can be linked. */
(() => {
  function filters() {
    const form = document.querySelector(".dl-filters");
    if (!form || form.dataset.ready) return;
    form.dataset.ready = "1";
    // A page has the filters it has fields for.
    const KEYS = ["q", "maker", "type", "speed", "poe", "status", "side", "accuracy", "sort"].filter((key) => form.elements[key]);
    const grid = document.querySelector(".dl-grid, .dl-overview tbody");
    const cards = [...grid.children];
    const count = document.querySelector(".dl-count");
    const reset = document.querySelector(".dl-reset");
    const empty = document.querySelector(".dl-empty");
    const request = empty.querySelector("a");
    const requestUrl = request.href;
    const field = (key) => form.elements[key];

    function read() {
      const params = new URLSearchParams(location.search);
      for (const key of KEYS) {
        const value = params.get(key) || "";
        const input = field(key);
        const known = input.tagName !== "SELECT" || [...input.options].some((o) => o.value === value);
        input.value = known ? value : "";
      }
    }

    function apply() {
      const v = Object.fromEntries(KEYS.map((key) => [key, field(key).value.trim()]));
      const words = v.q.toLowerCase().split(/\s+/).filter(Boolean);
      let shown = 0;
      for (const card of cards) {
        const d = card.dataset;
        // Side and accuracy have to fit the same view; the others step back.
        let views = !v.side && !v.accuracy;
        for (const view of card.querySelectorAll("[data-side]")) {
          const fits = (!v.side || view.dataset.side === v.side) && (!v.accuracy || view.dataset.accuracy === v.accuracy);
          view.classList.toggle("dl-dim", !fits);
          views ||= fits;
        }
        const hit = views && words.every((w) => d.search.includes(w)) &&
          (!v.maker || d.maker === v.maker) && (!v.type || d.type === v.type) &&
          (!v.speed || Number(d.speed) >= Number(v.speed)) &&
          (!v.poe || d.poe.split(" ").includes(v.poe)) && (!v.status || d.status === v.status);
        card.hidden = !hit;
        shown += hit;
      }
      const order = [...cards];
      if (v.sort === "model") order.sort((a, b) => a.dataset.model.localeCompare(b.dataset.model));
      if (v.sort === "speed") order.sort((a, b) => b.dataset.speed - a.dataset.speed);
      if ([...grid.children].some((card, i) => card !== order[i])) grid.append(...order);
      count.textContent = (shown === 1 ? count.dataset.one : count.dataset.many).replace("%", shown);
      empty.hidden = shown > 0;
      reset.hidden = !KEYS.some((key) => v[key]);
      const url = new URL(requestUrl);
      if (v.q) {
        url.searchParams.set("title", `Device request: ${v.q}`);
        url.searchParams.set("device", v.q);
      }
      request.href = url;
      const params = new URLSearchParams(KEYS.filter((key) => v[key]).map((key) => [key, v[key]]));
      history.replaceState(history.state, "", `${location.pathname}${params.size ? `?${params}` : ""}${location.hash}`);
    }

    form.addEventListener("input", apply);
    form.addEventListener("submit", (e) => e.preventDefault());
    reset.addEventListener("click", () => {
      for (const key of KEYS) field(key).value = "";
      apply();
      field("q").focus();
    });
    read();
    apply();
  }

  /* Pointing at a port or its table row marks both. */
  function ports() {
    const all = document.querySelectorAll(".dl-view [data-port], tr[data-port]");
    const mark = (name, on) => {
      for (const el of all) if (el.dataset.port === name) el.classList.toggle("dl-on", on);
    };
    for (const el of all) {
      if (el.dataset.ready) continue;
      el.dataset.ready = "1";
      el.addEventListener("pointerenter", () => mark(el.dataset.port, true));
      el.addEventListener("pointerleave", () => mark(el.dataset.port, false));
    }
  }

  /* The language links lead to the start page; go to the same page and the
     same filters instead. Every page exists in both languages. */
  document.addEventListener("click", (e) => {
    const link = e.target.closest?.("a[hreflang]");
    if (!link) return;
    const links = [...document.querySelectorAll("a[hreflang]")];
    const root = (lang) => new URL(links.find((a) => a.hreflang === lang).href).pathname;
    const here = location.pathname.startsWith(root("de")) ? root("de") : root("en");
    link.href = root(link.hreflang) + location.pathname.slice(here.length) + location.search;
    e.stopImmediatePropagation();
  }, true);

  const start = () => { filters(); ports(); };
  if (typeof document$ !== "undefined" && document$.subscribe) document$.subscribe(start);
  else if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
