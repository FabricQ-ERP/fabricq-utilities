/** @odoo-module **/
import { Component, useProps } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { standardActionServiceProps } from "@web/webclient/actions/action_plugin";

// Module page for a FabricQ industry app that is not installed yet.
export class FabricqModulePage extends Component {
    static template = "fabricq_suite.ModulePage";
    props = useProps(standardActionServiceProps);
    setup() {
        this.p = this.props.action.params || {};
    }
}
registry.category("actions").add("fabricq_module_page", FabricqModulePage);
