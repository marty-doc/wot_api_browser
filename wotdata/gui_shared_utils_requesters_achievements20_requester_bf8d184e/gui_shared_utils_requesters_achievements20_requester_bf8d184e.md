# gui.shared.utils.requesters.achievements20_requester runtime API

- Module: gui.shared.utils.requesters.achievements20_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:24Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.achievements20_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "Achievements20Requester", 
    "AchievementsLayoutStates", 
    "BigWorld", 
    "IAchievements20Requester", 
    "absolute_import", 
    "typing"
  ]
}

### gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester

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

### gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester", 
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

### gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester", 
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

### gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester", 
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

### gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester", 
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

### gui.shared.utils.requesters.achievements20_requester.Achievements20Requester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "getAchievementBitmask", 
    "getLayout", 
    "getLayoutLength", 
    "getLayoutState"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IAchievements20Requester"
  ]
}

### gui.shared.utils.requesters.achievements20_requester.Achievements20Requester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.Achievements20Requester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/achievements20_requester.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.achievements20_requester.Achievements20Requester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.Achievements20Requester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/achievements20_requester.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.achievements20_requester.Achievements20Requester.getAchievementBitmask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.Achievements20Requester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/achievements20_requester.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.achievements20_requester.Achievements20Requester.getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.Achievements20Requester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/achievements20_requester.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.achievements20_requester.Achievements20Requester.getLayoutLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.Achievements20Requester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/achievements20_requester.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.achievements20_requester.Achievements20Requester.getLayoutState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.Achievements20Requester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/achievements20_requester.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.achievements20_requester.AchievementsLayoutStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AUTO", 
    "MANUAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getAchievementBitmask", 
    "getLayout", 
    "getLayoutLength", 
    "getLayoutState"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester.getAchievementBitmask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester.getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1946, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester.getLayoutLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1956, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester.getLayoutState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1950, 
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

- gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.achievements20_requester.Achievements20Requester — DECLARES_METHOD → gui.shared.utils.requesters.achievements20_requester.Achievements20Requester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.Achievements20Requester — DECLARES_METHOD → gui.shared.utils.requesters.achievements20_requester.Achievements20Requester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.Achievements20Requester — DECLARES_METHOD → gui.shared.utils.requesters.achievements20_requester.Achievements20Requester.getAchievementBitmask (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.Achievements20Requester — DECLARES_METHOD → gui.shared.utils.requesters.achievements20_requester.Achievements20Requester.getLayout (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.Achievements20Requester — DECLARES_METHOD → gui.shared.utils.requesters.achievements20_requester.Achievements20Requester.getLayoutLength (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.Achievements20Requester — DECLARES_METHOD → gui.shared.utils.requesters.achievements20_requester.Achievements20Requester.getLayoutState (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.Achievements20Requester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.achievements20_requester.Achievements20Requester — INHERITS → skeletons.gui.shared.utils.requesters.IAchievements20Requester (Runtime class __bases__)
- gui.shared.utils.requesters.achievements20_requester.AchievementsLayoutStates — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester — DECLARES_METHOD → gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester.getAchievementBitmask (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester — DECLARES_METHOD → gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester.getLayout (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester — DECLARES_METHOD → gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester.getLayoutLength (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester — DECLARES_METHOD → gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester.getLayoutState (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.achievements20_requester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.achievements20_requester — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:24Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 21 relationships.
