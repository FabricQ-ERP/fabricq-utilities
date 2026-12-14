/** @odoo-module **/
import { Component, onWillStart, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class FabricqWorkspace extends Component {
    static template = "fabricq_workspace.Workspace";
    static props = ["*"];

    setup() {
        this.orm = useService("orm");
        this.action = useService("action");
        this.state = useState({ data: null });
        onWillStart(() => this.load());
    }

    async load() {
        this.state.data = await this.orm.call("res.users", "fabricq_workspace_data", []);
    }

    openTile(tile) {
        const a = tile.action;
        this.action.doAction({
            type: "ir.actions.act_window",
            name: a.name,
            res_model: a.res_model,
            domain: a.domain,
            views: [[false, "list"], [false, "kanban"], [false, "form"]],
            target: "current",
        });
    }

    openQuick(item) {
        const a = item.action;
        this.action.doAction({
            type: "ir.actions.act_window",
            name: a.name,
            res_model: a.res_model,
            views: [[false, "form"]],
            context: a.context,
            target: "current",
        });
    }
}

registry.category("actions").add("fabricq_workspace", FabricqWorkspace);
