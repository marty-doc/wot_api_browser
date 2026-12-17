# gui.battle_results.reusable.sort_keys runtime API

- Module: gui.battle_results.reusable.sort_keys
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:29Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.battle_results.reusable.sort_keys

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 2, 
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
  "owner_class": "gui.battle_results.reusable.sort_keys.AchievementSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/sort_keys.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.sort_keys.RankedVehicleXpSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "gui.battle_results.reusable.sort_keys.RankedVehicleXpSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/sort_keys.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.sort_keys.SortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "gui.battle_results.reusable.sort_keys.SortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/sort_key.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.sort_keys.TeamItemSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "gui.battle_results.reusable.sort_keys.TeamItemSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/sort_keys.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.sort_keys.VehicleInfoSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "gui.battle_results.reusable.sort_keys.VehicleInfoSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/sort_keys.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.sort_keys.VehicleXpSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "gui.battle_results.reusable.sort_keys.VehicleXpSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/sort_keys.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.sort_keys._VehicleSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "gui.battle_results.reusable.sort_keys._VehicleSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/sort_keys.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.sort_keys.placeSortKey

- Kind: function
- Signature: (a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "a"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/sort_keys.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T12:07:29Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
