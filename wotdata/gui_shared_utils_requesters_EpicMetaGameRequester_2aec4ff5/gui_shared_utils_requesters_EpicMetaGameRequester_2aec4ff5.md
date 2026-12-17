# gui.shared.utils.requesters.EpicMetaGameRequester runtime API

- Module: gui.shared.utils.requesters.EpicMetaGameRequester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:30Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.EpicMetaGameRequester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "EpicMetaGameRequester", 
    "IEpicMetaGameRequester", 
    "absolute_import", 
    "division", 
    "old_div", 
    "typing"
  ]
}

### gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

### gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "averageXP", 
    "battleCount", 
    "playerLevelInfo", 
    "seasonData", 
    "selectedSkills", 
    "skillLevels", 
    "skillPoints"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IEpicMetaGameRequester"
  ]
}

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/EpicMetaGameRequester.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/EpicMetaGameRequester.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.averageXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester"
}

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.battleCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester"
}

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.playerLevelInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester"
}

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.seasonData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester"
}

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.selectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/EpicMetaGameRequester.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.skillLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester"
}

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.skillPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester"
}

### gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "averageXP", 
    "battleCount", 
    "playerLevelInfo", 
    "seasonData", 
    "selectedSkills", 
    "skillLevels", 
    "skillPoints"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.averageXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester"
}

### gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.battleCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester"
}

### gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.playerLevelInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester"
}

### gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.seasonData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester"
}

### gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.selectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.skillLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester"
}

### gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.skillPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester"
}

### gui.shared.utils.requesters.EpicMetaGameRequester.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/past/utils/__init__.py", 
    "first_line": 85, 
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

- gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester — DECLARES_METHOD → gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester — DECLARES_METHOD → gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester — DECLARES_METHOD → gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.selectedSkills (Runtime class dictionary)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.averageXP (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.battleCount (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.playerLevelInfo (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.seasonData (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.skillLevels (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.skillPoints (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester — INHERITS → skeletons.gui.shared.utils.requesters.IEpicMetaGameRequester (Runtime class __bases__)
- gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester — DECLARES_METHOD → gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.selectedSkills (Runtime class dictionary)
- gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.averageXP (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.battleCount (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.playerLevelInfo (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.seasonData (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.skillLevels (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.skillPoints (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.EpicMetaGameRequester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.EpicMetaGameRequester — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:30Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 26 relationships.
