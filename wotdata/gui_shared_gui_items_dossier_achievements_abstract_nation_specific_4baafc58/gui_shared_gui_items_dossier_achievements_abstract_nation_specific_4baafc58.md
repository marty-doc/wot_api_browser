# gui.shared.gui_items.dossier.achievements.abstract.nation_specific runtime API

- Module: gui.shared.gui_items.dossier.achievements.abstract.nation_specific
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:11Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "attribute_count": 11, 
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
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/nation_specific.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._getAllSuitableVehicles

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/nation_specific.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._getDoneStatus

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/nation_specific.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/nation_specific.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._readValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/nation_specific.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement.getNationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/nation_specific.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement.getVehiclesListTitle

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/nation_specific.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement.makeFullName

- Kind: method
- Signature: (cls, name, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/nation_specific.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/simple_progress.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/simple_progress.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/simple_progress.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement.getProgressValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/simple_progress.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement.hasProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/simple_progress.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement.isInNear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/simple_progress.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "cmp(x, y) -> integer\n\nReturn negative if x<y, zero if x==y, positive if x>y.", 
    "kind": "native_callable"
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.getDossiersCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/cache.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.nationSortKeyByIndex

- Kind: function
- Signature: (index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 122, 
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

- 2026-12-17T12:45:11Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 17 relationships.
