# gui.shared.gui_items.dossier.achievements.abstract.nation_specific runtime API

- Module: gui.shared.gui_items.dossier.achievements.abstract.nation_specific
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:07Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "NationSpecificAchievement", 
    "SimpleProgressAchievement", 
    "absolute_import", 
    "cache", 
    "cmp", 
    "getDossiersCache", 
    "nationSortKeyByIndex"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_LIST_NAME", 
    "_NATIONAL_VEHICLES", 
    "_compare", 
    "_getAllSuitableVehicles", 
    "_getDoneStatus", 
    "_nationID", 
    "_readLevelUpTotalValue", 
    "_readValue", 
    "getNationID", 
    "getVehiclesListTitle", 
    "makeFullName"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._getAllSuitableVehicles

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._getDoneStatus

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._readValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement.getNationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement.getVehiclesListTitle

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement.makeFullName

- Kind: method
- Signature: (cls, name, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_progressValue", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "_readProgressValue", 
    "getProgressValue", 
    "hasProgress", 
    "isInNear"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement.getProgressValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement.hasProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement.isInNear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.getDossiersCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.nationSortKeyByIndex

- Kind: function
- Signature: (index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._getAllSuitableVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._getDoneStatus (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement.getNationID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement.getVehiclesListTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement.makeFullName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement.hasProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement.isInNear (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific — IMPORTS → dossiers2.custom.cache (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:07Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 17 relationships.
