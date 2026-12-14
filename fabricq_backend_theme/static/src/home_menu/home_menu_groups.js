/** @odoo-module **/
// FabricQ: home screen apps shown in named groups across the full screen width.
import { HomeMenu } from "@web_enterprise/webclient/home_menu/home_menu";
import { patch } from "@web/core/utils/patch";

const GROUPS = [
    ["Mans darbs", "fq-personal", ["fabricq_workspace.menu_workspace_root", "calendar.mail_menu_calendar", "project_todo.menu_todo_todos",
        "spreadsheet_dashboard.spreadsheet_dashboard_menu_root", "approvals.approvals_menu_root", "hr_expense.menu_hr_expense_root", "mail.menu_root_discuss"]],
    ["FabricQ ūdenssaimniecība", "fq-industry", ["fabricq_utility_base.menu_fabricq_utility_root", "fabricq_suite.menu_billing", "fabricq_suite.menu_payplans",
        "fabricq_suite.menu_network", "fabricq_suite.menu_contracts", "fabricq_suite.menu_procplan", "fabricq_suite.menu_invest"]],
    ["Klienti", "fq-customers", ["helpdesk.menu_helpdesk_root", "mass_mailing.mass_mailing_menu_root", "mass_mailing_sms.mass_mailing_sms_menu_root",
        "marketing_automation.marketing_automation_menu", "voip.menu_voip_root", "appointment.main_menu_appointments", "contacts.menu_contacts"]],
    ["Apkope un loģistika", "fq-ops", ["maintenance.menu_maintenance_title", "planning.planning_menu_root", "project.menu_main_pm", "fleet.menu_root",
        "stock.menu_stock_root", "stock_barcode.stock_barcode_menu", "quality_control.menu_quality_root", "repair.menu_repair_order"]],
    ["Finanses un iepirkumi", "fq-finance", ["accountant.menu_accounting", "account.menu_finance", "purchase.menu_purchase_root"]],
    ["Personāls", "fq-hr", ["hr.menu_hr_root", "hr_holidays.menu_hr_holidays_root", "hr_attendance.menu_hr_attendance_root", "hr_timesheet.timesheet_menu_root",
        "hr_payroll.menu_hr_payroll_root", "hr_appraisal.menu_hr_appraisal_root", "hr_recruitment.menu_hr_recruitment_root"]],
    ["Dokumenti un zināšanas", "fq-docs", ["documents.menu_root", "sign.menu_document", "knowledge.knowledge_menu_root", "website.menu_website_configuration"]],
];
const OTHER = ["Sistēma", "fq-system"];

patch(HomeMenu.prototype, {
    get fqGroups() {
        const apps = this.displayedApps;
        const byXmlid = new Map();
        apps.forEach((app, index) => byXmlid.set(app.xmlid, { app, index }));
        const used = new Set();
        const groups = [];
        for (const [name, key, xmlids] of GROUPS) {
            const items = xmlids.filter((x) => byXmlid.has(x)).map((x) => (used.add(x), byXmlid.get(x)));
            if (items.length) {
                groups.push({ name, key, items });
            }
        }
        const rest = apps.map((app, index) => ({ app, index })).filter((it) => !used.has(it.app.xmlid));
        if (rest.length) {
            groups.push({ name: OTHER[0], key: OTHER[1], items: rest });
        }
        return groups;
    },
});
