# gui.battle_results.reusable.sort_keys runtime API

- Module: gui.battle_results.reusable.sort_keys
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:41Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.battle_results.reusable.sort_keys

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AchievementSortKey", 
    "RankedVehicleXpSortKey", 
    "SortKey", 
    "TeamItemSortKey", 
    "Vehicle", 
    "VehicleInfoSortKey", 
    "VehicleXpSortKey", 
    "_VehicleSortKey", 
    "placeSortKey"
  ]
}

### gui.battle_results.reusable.sort_keys.AchievementSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_cmp", 
    "achievement"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

### gui.battle_results.reusable.sort_keys.AchievementSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.sort_keys.AchievementSortKey"
}

### gui.battle_results.reusable.sort_keys.RankedVehicleXpSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_results.reusable.sort_keys._VehicleSortKey"
  ]
}

### gui.battle_results.reusable.sort_keys.RankedVehicleXpSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.sort_keys.RankedVehicleXpSortKey"
}

### gui.battle_results.reusable.sort_keys.SortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.sort_keys.SortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.sort_keys.SortKey"
}

### gui.battle_results.reusable.sort_keys.TeamItemSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_results.reusable.sort_keys._VehicleSortKey"
  ]
}

### gui.battle_results.reusable.sort_keys.TeamItemSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.sort_keys.TeamItemSortKey"
}

### gui.battle_results.reusable.sort_keys.VehicleInfoSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_results.reusable.sort_keys._VehicleSortKey"
  ]
}

### gui.battle_results.reusable.sort_keys.VehicleInfoSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.sort_keys.VehicleInfoSortKey"
}

### gui.battle_results.reusable.sort_keys.VehicleXpSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_results.reusable.sort_keys._VehicleSortKey"
  ]
}

### gui.battle_results.reusable.sort_keys.VehicleXpSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.sort_keys.VehicleXpSortKey"
}

### gui.battle_results.reusable.sort_keys._VehicleSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_cmp", 
    "info"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

### gui.battle_results.reusable.sort_keys._VehicleSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.sort_keys._VehicleSortKey"
}

### gui.battle_results.reusable.sort_keys.placeSortKey

- Kind: function
- Signature: (a)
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

- gui.battle_results.reusable.sort_keys.AchievementSortKey — DECLARES_METHOD → gui.battle_results.reusable.sort_keys.AchievementSortKey._cmp (Runtime class dictionary)
- gui.battle_results.reusable.sort_keys.AchievementSortKey — INHERITS → gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.battle_results.reusable.sort_keys.RankedVehicleXpSortKey — DECLARES_METHOD → gui.battle_results.reusable.sort_keys.RankedVehicleXpSortKey._cmp (Runtime class dictionary)
- gui.battle_results.reusable.sort_keys.RankedVehicleXpSortKey — INHERITS → gui.battle_results.reusable.sort_keys._VehicleSortKey (Runtime class __bases__)
- gui.battle_results.reusable.sort_keys.SortKey — DECLARES_METHOD → gui.battle_results.reusable.sort_keys.SortKey._cmp (Runtime class dictionary)
- gui.battle_results.reusable.sort_keys.SortKey — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.sort_keys.TeamItemSortKey — DECLARES_METHOD → gui.battle_results.reusable.sort_keys.TeamItemSortKey._cmp (Runtime class dictionary)
- gui.battle_results.reusable.sort_keys.TeamItemSortKey — INHERITS → gui.battle_results.reusable.sort_keys._VehicleSortKey (Runtime class __bases__)
- gui.battle_results.reusable.sort_keys.VehicleInfoSortKey — DECLARES_METHOD → gui.battle_results.reusable.sort_keys.VehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_results.reusable.sort_keys.VehicleInfoSortKey — INHERITS → gui.battle_results.reusable.sort_keys._VehicleSortKey (Runtime class __bases__)
- gui.battle_results.reusable.sort_keys.VehicleXpSortKey — DECLARES_METHOD → gui.battle_results.reusable.sort_keys.VehicleXpSortKey._cmp (Runtime class dictionary)
- gui.battle_results.reusable.sort_keys.VehicleXpSortKey — INHERITS → gui.battle_results.reusable.sort_keys._VehicleSortKey (Runtime class __bases__)
- gui.battle_results.reusable.sort_keys._VehicleSortKey — DECLARES_METHOD → gui.battle_results.reusable.sort_keys._VehicleSortKey._cmp (Runtime class dictionary)
- gui.battle_results.reusable.sort_keys._VehicleSortKey — INHERITS → gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.battle_results.reusable.sort_keys — IMPORTS → gui.shared.gui_items.Vehicle (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:25Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
