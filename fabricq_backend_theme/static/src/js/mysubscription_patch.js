/** FabricQ: the "My Subscription" dashboard lists databases via /web/database/list.
 *  This server runs with list_db = False (database manager disabled), so that call
 *  fails and Odoo shows an "Access denied" dialog. Fall back to the current database. */
import { onWillStart, signal } from "@odoo/owl";
import { patch } from "@web/core/utils/patch";
import { session } from "@web/session";
import { user } from "@web/core/user";
import { rpc } from "@web/core/network/rpc";
import { useService } from "@web/core/utils/hooks";
import { DatabaseSection } from "@mysubscription/database_section";

patch(DatabaseSection.prototype, {
    setup() {
        // Same as the original setup, with the database list call guarded.
        this.serverVersion = session.server_version;
        this.dialog = useService("dialog");
        this.currentDbName = signal(session.db);
        onWillStart(async () => {
            try {
                this.databases = await rpc("/web/database/list", {}, { silent: true });
            } catch {
                this.databases = [session.db];
            }
            this.isSystem = await user.hasGroup("base.group_system");
        });
    },
});
