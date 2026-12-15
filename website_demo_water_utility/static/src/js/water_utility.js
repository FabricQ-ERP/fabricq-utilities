/** @odoo-module **/
// Demo water utility homepage: planned-works address filter and today's date.
function initWaterUtility() {
    const root = document.querySelector(".o_water_utility");
    if (!root || root.dataset.wuReady) return;
    root.dataset.wuReady = "1";
    // Today's date, filled only on the live page: inside the Website editor (an iframe) the
    // placeholder stays, so saving the page never freezes a date into it.
    if (window.frameElement === null) {
        const months = ["janvāris", "februāris", "marts", "aprīlis", "maijs", "jūnijs", "jūlijs",
            "augusts", "septembris", "oktobris", "novembris", "decembris"];
        const d = new Date();
        const today = `${d.getFullYear()}. gada ${d.getDate()}. ${months[d.getMonth()]}`;
        root.querySelectorAll("[data-wu-today]").forEach((el) => { el.textContent = today; });
    }

    const input = root.querySelector("#wu-address");
    const rows = [...root.querySelectorAll(".wu-works tbody tr")];
    const empty = root.querySelector(".wu-works-empty");
    const filter = () => {
        const q = (input.value || "").trim().toLocaleLowerCase("lv-LV");
        let shown = 0;
        rows.forEach((tr) => {
            const hit = !q || tr.dataset.street.toLocaleLowerCase("lv-LV").includes(q);
            tr.hidden = !hit;
            if (hit) shown++;
        });
        if (empty) empty.hidden = shown > 0;
    };
    if (input) {
        input.addEventListener("input", filter);
        const form = root.querySelector(".wu-check");
        form && form.addEventListener("submit", (ev) => {
            ev.preventDefault();
            filter();
            root.querySelector("#darbi").scrollIntoView({ behavior: "smooth" });
        });
    }
}
if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initWaterUtility);
} else {
    initWaterUtility();
}
