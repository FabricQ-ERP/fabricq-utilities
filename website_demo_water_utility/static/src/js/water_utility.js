/** @odoo-module **/
// Demo water utility homepage: today's date in the status board and the planned-works address filter.
function initWaterUtility() {
    const root = document.querySelector(".o_water_utility");
    if (!root || root.dataset.wuReady) return;
    root.dataset.wuReady = "1";
    const today = new Date().toLocaleDateString("lv-LV", { day: "numeric", month: "long", year: "numeric" });
    root.querySelectorAll("[data-wu-today]").forEach((el) => { el.textContent = today; });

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
