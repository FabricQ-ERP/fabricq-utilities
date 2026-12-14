/** @odoo-module **/

document.addEventListener("DOMContentLoaded", () => {
    const counters = document.querySelectorAll(".o_water_utility [data-wu-count]");
    if (!counters.length || !("IntersectionObserver" in window)) {
        counters.forEach((el) => { el.textContent = el.dataset.wuCount; });
        return;
    }
    const observer = new IntersectionObserver((entries, obs) => {
        entries.forEach((entry) => {
            if (!entry.isIntersecting) return;
            const el = entry.target;
            const target = Number(el.dataset.wuCount || 0);
            const duration = 1100;
            const start = performance.now();
            const tick = (now) => {
                const progress = Math.min((now - start) / duration, 1);
                const eased = 1 - Math.pow(1 - progress, 3);
                el.textContent = Math.round(target * eased).toLocaleString("lv-LV");
                if (progress < 1) requestAnimationFrame(tick);
            };
            requestAnimationFrame(tick);
            obs.unobserve(el);
        });
    }, { threshold: 0.35 });
    counters.forEach((el) => observer.observe(el));
});
