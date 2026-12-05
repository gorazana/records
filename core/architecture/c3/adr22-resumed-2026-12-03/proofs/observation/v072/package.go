// Code generated from the "retired" entry of modules.lock.json. DO NOT EDIT.
// Regenerate it whenever that entry changes (module:remove and module:purge do).

package bootstrap

import "github.com/gorazana/core/module"

// RetiredModules lists removed modules whose tables are still retained. The
// tenant store accepts and carries those tables until module:purge drops
// them; nothing here creates or migrates a table.
func RetiredModules() []module.RetiredModule {
	return []module.RetiredModule{
		{
			Key:        "archive",
			Tables:     module.RetiredNames{Landlord: []string{"archive_meta"}, Tenant: []string{"archive_parent", "archive_child"}},
			Migrations: module.RetiredNames{Landlord: nil, Tenant: []string{"parent_history", "child_history"}},
			Names:      []string{"archive.run"},
		},
	}
}

// PurgedTables lists tenant tables module:purge removed. A backup taken
// before the purge still lists them; restore accepts it and skips them.
func PurgedTables() []string {
	return []string{"archive_obsolete"}
}
