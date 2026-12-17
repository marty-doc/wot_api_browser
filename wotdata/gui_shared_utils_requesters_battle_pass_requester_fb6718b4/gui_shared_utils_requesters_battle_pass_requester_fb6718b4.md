# gui.shared.utils.requesters.battle_pass_requester runtime API

- Module: gui.shared.utils.requesters.battle_pass_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:26Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.battle_pass_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BATTLE_PASS_PDATA_KEY", 
    "BattlePassRequester", 
    "BigWorld", 
    "IBattlePassRequester", 
    "absolute_import"
  ]
}

### gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester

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

### gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester", 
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

### gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester", 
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

### gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester", 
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

### gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester", 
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

### gui.shared.utils.requesters.battle_pass_requester.BATTLE_PASS_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "getActiveChapterID", 
    "getChapterStats", 
    "getCurrentLevelByChapterID", 
    "getNonChapterPoints", 
    "getPointsByChapterID", 
    "getPointsForVehicle", 
    "getSeasonID", 
    "getState"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IBattlePassRequester"
  ]
}

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester", 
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
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getActiveChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getChapterStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getCurrentLevelByChapterID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getNonChapterPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getPointsByChapterID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getPointsForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getActiveChapterID", 
    "getChapterStats", 
    "getCurrentLevelByChapterID", 
    "getNonChapterPoints", 
    "getPointsByChapterID", 
    "getPointsForVehicle", 
    "getSeasonID", 
    "getState"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getActiveChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getChapterStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getCurrentLevelByChapterID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getNonChapterPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getPointsByChapterID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1901, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getPointsForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1881, 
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

- gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getActiveChapterID (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getChapterStats (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getCurrentLevelByChapterID (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getNonChapterPoints (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getPointsByChapterID (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getPointsForVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getSeasonID (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getState (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester — INHERITS → skeletons.gui.shared.utils.requesters.IBattlePassRequester (Runtime class __bases__)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getActiveChapterID (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getChapterStats (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getCurrentLevelByChapterID (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getNonChapterPoints (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getPointsByChapterID (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getPointsForVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getSeasonID (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester — DECLARES_METHOD → gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getState (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.battle_pass_requester — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:26Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 27 relationships.
