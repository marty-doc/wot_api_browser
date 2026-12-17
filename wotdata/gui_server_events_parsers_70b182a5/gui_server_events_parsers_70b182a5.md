# gui.server_events.parsers runtime API

- Module: gui.server_events.parsers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:19Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### gui.server_events.parsers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AccountRequirements", 
    "BonusConditions", 
    "CLASS_TYPE", 
    "ConditionsParser", 
    "CumulativeResult", 
    "IItemsCache", 
    "MapsTrainingPostBattleConditions", 
    "PostBattleConditions", 
    "PreBattleConditions", 
    "REQ_CRITERIA", 
    "SoftException", 
    "TokenQuestAccountRequirements", 
    "VehicleRequirements", 
    "conditions", 
    "dependency", 
    "formatters", 
    "typing", 
    "weakref"
  ]
}

### gui.server_events.parsers.AccountRequirements

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_handleCondition", 
    "clearItemsCache", 
    "getTokens", 
    "hasIGRCondition", 
    "isAvailable"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

### gui.server_events.parsers.AccountRequirements._handleCondition

- Kind: method
- Signature: (self, name, data, uniqueName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.AccountRequirements", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "data", 
      "uniqueName", 
      "group"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.AccountRequirements.clearItemsCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.AccountRequirements", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.AccountRequirements.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.AccountRequirements", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.AccountRequirements.hasIGRCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.AccountRequirements", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.AccountRequirements.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.AccountRequirements", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.BonusConditions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_handleCondition", 
    "getBonusLimit", 
    "getGroupByValue", 
    "getProgress", 
    "isDaily", 
    "isGroupProgressCompleted", 
    "isInRow", 
    "isWeekly", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

### gui.server_events.parsers.BonusConditions._handleCondition

- Kind: method
- Signature: (self, name, data, uniqueName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.BonusConditions", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "data", 
      "uniqueName", 
      "group"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.BonusConditions.getBonusLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.BonusConditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.BonusConditions.getGroupByValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.BonusConditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.BonusConditions.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.BonusConditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.BonusConditions.isDaily

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.BonusConditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.BonusConditions.isGroupProgressCompleted

- Kind: method
- Signature: (self, groupByKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.BonusConditions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupByKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.BonusConditions.isInRow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.BonusConditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.BonusConditions.isWeekly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.BonusConditions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.CLASS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CONDITION", 
    "CONDITION_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.server_events.parsers.ConditionsParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "LOGICAL_OPS", 
    "NEGATIVE_OP", 
    "_ConditionsParser__forEachNode", 
    "_handleCondition", 
    "_parse", 
    "_parseNode", 
    "clearCache", 
    "forEachNodeInTree", 
    "getConditions", 
    "getSection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.parsers.ConditionsParser._ConditionsParser__forEachNode

- Kind: method
- Signature: (self, group, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.ConditionsParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "group", 
      "handler"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.ConditionsParser._handleCondition

- Kind: method
- Signature: (self, name, data, uniqueName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.ConditionsParser", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "data", 
      "uniqueName", 
      "group"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.ConditionsParser._parse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.ConditionsParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.ConditionsParser._parseNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.ConditionsParser", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "uniquePath", 
      "section", 
      "group", 
      "isNegative"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.ConditionsParser.clearCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.ConditionsParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.ConditionsParser.forEachNodeInTree

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.ConditionsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.ConditionsParser.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.ConditionsParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.ConditionsParser.getSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.ConditionsParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.CumulativeResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_CumulativeResult__getLabelString", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getBonusData", 
    "getKey", 
    "getTotalValue", 
    "getUserString", 
    "keyName"
  ], 
  "bases": [
    "gui.server_events.conditions.Cumulativable"
  ]
}

### gui.server_events.parsers.CumulativeResult._CumulativeResult__getLabelString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.CumulativeResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.CumulativeResult.getBonusData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.CumulativeResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.CumulativeResult.getKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.CumulativeResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1752, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.CumulativeResult.getTotalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.CumulativeResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.CumulativeResult.getUserString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.CumulativeResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.CumulativeResult.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.parsers.CumulativeResult"
}

### gui.server_events.parsers.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.server_events.parsers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.parsers.IItemsCache"
}

### gui.server_events.parsers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.parsers.IItemsCache"
}

### gui.server_events.parsers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.parsers.IItemsCache"
}

### gui.server_events.parsers.MapsTrainingPostBattleConditions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_handleCondition"
  ], 
  "bases": [
    "gui.server_events.parsers.PostBattleConditions"
  ]
}

### gui.server_events.parsers.MapsTrainingPostBattleConditions._handleCondition

- Kind: method
- Signature: (self, name, data, uniqueName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.MapsTrainingPostBattleConditions", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "data", 
      "uniqueName", 
      "group"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.PostBattleConditions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_handleCondition"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

### gui.server_events.parsers.PostBattleConditions._handleCondition

- Kind: method
- Signature: (self, name, data, uniqueName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.PostBattleConditions", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "data", 
      "uniqueName", 
      "group"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.PreBattleConditions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_handleCondition"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

### gui.server_events.parsers.PreBattleConditions._handleCondition

- Kind: method
- Signature: (self, name, data, uniqueName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.PreBattleConditions", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "data", 
      "uniqueName", 
      "group"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.parsers.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.server_events.parsers.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.server_events.parsers.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.server_events.parsers.TokenQuestAccountRequirements

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_handleCondition"
  ], 
  "bases": [
    "gui.server_events.parsers.AccountRequirements"
  ]
}

### gui.server_events.parsers.TokenQuestAccountRequirements._handleCondition

- Kind: method
- Signature: (self, name, data, uniqueName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.TokenQuestAccountRequirements", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "data", 
      "uniqueName", 
      "group"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.VehicleRequirements

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_handleCondition", 
    "clearItemsCache", 
    "getSuitableVehicles", 
    "isAnyVehicleAcceptable", 
    "isAvailable", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

### gui.server_events.parsers.VehicleRequirements._handleCondition

- Kind: method
- Signature: (self, name, data, uniqueName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.VehicleRequirements", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "data", 
      "uniqueName", 
      "group"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.VehicleRequirements.clearItemsCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.VehicleRequirements", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.VehicleRequirements.getSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.VehicleRequirements", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.VehicleRequirements.isAnyVehicleAcceptable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.VehicleRequirements", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.parsers.VehicleRequirements.isAvailable

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.parsers.VehicleRequirements", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/parsers.py", 
    "first_line": 218, 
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

- gui.server_events.parsers.AccountRequirements — DECLARES_METHOD → gui.server_events.parsers.AccountRequirements._handleCondition (Runtime class dictionary)
- gui.server_events.parsers.AccountRequirements — DECLARES_METHOD → gui.server_events.parsers.AccountRequirements.clearItemsCache (Runtime class dictionary)
- gui.server_events.parsers.AccountRequirements — DECLARES_METHOD → gui.server_events.parsers.AccountRequirements.getTokens (Runtime class dictionary)
- gui.server_events.parsers.AccountRequirements — DECLARES_METHOD → gui.server_events.parsers.AccountRequirements.hasIGRCondition (Runtime class dictionary)
- gui.server_events.parsers.AccountRequirements — DECLARES_METHOD → gui.server_events.parsers.AccountRequirements.isAvailable (Runtime class dictionary)
- gui.server_events.parsers.AccountRequirements — INHERITS → gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.parsers.BonusConditions — DECLARES_METHOD → gui.server_events.parsers.BonusConditions._handleCondition (Runtime class dictionary)
- gui.server_events.parsers.BonusConditions — DECLARES_METHOD → gui.server_events.parsers.BonusConditions.getBonusLimit (Runtime class dictionary)
- gui.server_events.parsers.BonusConditions — DECLARES_METHOD → gui.server_events.parsers.BonusConditions.getGroupByValue (Runtime class dictionary)
- gui.server_events.parsers.BonusConditions — DECLARES_METHOD → gui.server_events.parsers.BonusConditions.getProgress (Runtime class dictionary)
- gui.server_events.parsers.BonusConditions — DECLARES_METHOD → gui.server_events.parsers.BonusConditions.isDaily (Runtime class dictionary)
- gui.server_events.parsers.BonusConditions — DECLARES_METHOD → gui.server_events.parsers.BonusConditions.isGroupProgressCompleted (Runtime class dictionary)
- gui.server_events.parsers.BonusConditions — DECLARES_METHOD → gui.server_events.parsers.BonusConditions.isInRow (Runtime class dictionary)
- gui.server_events.parsers.BonusConditions — DECLARES_METHOD → gui.server_events.parsers.BonusConditions.isWeekly (Runtime class dictionary)
- gui.server_events.parsers.BonusConditions — INHERITS → gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.parsers.CLASS_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.parsers.ConditionsParser — DECLARES_METHOD → gui.server_events.parsers.ConditionsParser._ConditionsParser__forEachNode (Runtime class dictionary)
- gui.server_events.parsers.ConditionsParser — DECLARES_METHOD → gui.server_events.parsers.ConditionsParser._handleCondition (Runtime class dictionary)
- gui.server_events.parsers.ConditionsParser — DECLARES_METHOD → gui.server_events.parsers.ConditionsParser._parse (Runtime class dictionary)
- gui.server_events.parsers.ConditionsParser — DECLARES_METHOD → gui.server_events.parsers.ConditionsParser._parseNode (Runtime class dictionary)
- gui.server_events.parsers.ConditionsParser — DECLARES_METHOD → gui.server_events.parsers.ConditionsParser.clearCache (Runtime class dictionary)
- gui.server_events.parsers.ConditionsParser — DECLARES_METHOD → gui.server_events.parsers.ConditionsParser.forEachNodeInTree (Runtime class dictionary)
- gui.server_events.parsers.ConditionsParser — DECLARES_METHOD → gui.server_events.parsers.ConditionsParser.getConditions (Runtime class dictionary)
- gui.server_events.parsers.ConditionsParser — DECLARES_METHOD → gui.server_events.parsers.ConditionsParser.getSection (Runtime class dictionary)
- gui.server_events.parsers.ConditionsParser — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.parsers.CumulativeResult — DECLARES_METHOD → gui.server_events.parsers.CumulativeResult._CumulativeResult__getLabelString (Runtime class dictionary)
- gui.server_events.parsers.CumulativeResult — DECLARES_METHOD → gui.server_events.parsers.CumulativeResult.getBonusData (Runtime class dictionary)
- gui.server_events.parsers.CumulativeResult — DECLARES_METHOD → gui.server_events.parsers.CumulativeResult.getKey (Runtime class dictionary)
- gui.server_events.parsers.CumulativeResult — DECLARES_METHOD → gui.server_events.parsers.CumulativeResult.getTotalValue (Runtime class dictionary)
- gui.server_events.parsers.CumulativeResult — DECLARES_METHOD → gui.server_events.parsers.CumulativeResult.getUserString (Runtime class dictionary)
- gui.server_events.parsers.CumulativeResult — DECLARES_PROPERTY → gui.server_events.parsers.CumulativeResult.keyName (Runtime property descriptor)
- gui.server_events.parsers.CumulativeResult — INHERITS → gui.server_events.conditions.Cumulativable (Runtime class __bases__)
- gui.server_events.parsers.IItemsCache — DECLARES_METHOD → gui.server_events.parsers.IItemsCache.fini (Runtime class dictionary)
- gui.server_events.parsers.IItemsCache — DECLARES_METHOD → gui.server_events.parsers.IItemsCache.init (Runtime class dictionary)
- gui.server_events.parsers.IItemsCache — DECLARES_METHOD → gui.server_events.parsers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.server_events.parsers.IItemsCache — DECLARES_METHOD → gui.server_events.parsers.IItemsCache.update (Runtime class dictionary)
- gui.server_events.parsers.IItemsCache — DECLARES_PROPERTY → gui.server_events.parsers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.server_events.parsers.IItemsCache — DECLARES_PROPERTY → gui.server_events.parsers.IItemsCache.items (Runtime property descriptor)
- gui.server_events.parsers.IItemsCache — DECLARES_PROPERTY → gui.server_events.parsers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.server_events.parsers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.server_events.parsers.MapsTrainingPostBattleConditions — DECLARES_METHOD → gui.server_events.parsers.MapsTrainingPostBattleConditions._handleCondition (Runtime class dictionary)
- gui.server_events.parsers.MapsTrainingPostBattleConditions — INHERITS → gui.server_events.parsers.PostBattleConditions (Runtime class __bases__)
- gui.server_events.parsers.PostBattleConditions — DECLARES_METHOD → gui.server_events.parsers.PostBattleConditions._handleCondition (Runtime class dictionary)
- gui.server_events.parsers.PostBattleConditions — INHERITS → gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.parsers.PreBattleConditions — DECLARES_METHOD → gui.server_events.parsers.PreBattleConditions._handleCondition (Runtime class dictionary)
- gui.server_events.parsers.PreBattleConditions — INHERITS → gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.parsers.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.parsers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.parsers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.parsers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.parsers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.parsers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.parsers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.parsers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.parsers.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.server_events.parsers.TokenQuestAccountRequirements — DECLARES_METHOD → gui.server_events.parsers.TokenQuestAccountRequirements._handleCondition (Runtime class dictionary)
- gui.server_events.parsers.TokenQuestAccountRequirements — INHERITS → gui.server_events.parsers.AccountRequirements (Runtime class __bases__)
- gui.server_events.parsers.VehicleRequirements — DECLARES_METHOD → gui.server_events.parsers.VehicleRequirements._handleCondition (Runtime class dictionary)
- gui.server_events.parsers.VehicleRequirements — DECLARES_METHOD → gui.server_events.parsers.VehicleRequirements.clearItemsCache (Runtime class dictionary)
- gui.server_events.parsers.VehicleRequirements — DECLARES_METHOD → gui.server_events.parsers.VehicleRequirements.getSuitableVehicles (Runtime class dictionary)
- gui.server_events.parsers.VehicleRequirements — DECLARES_METHOD → gui.server_events.parsers.VehicleRequirements.isAnyVehicleAcceptable (Runtime class dictionary)
- gui.server_events.parsers.VehicleRequirements — DECLARES_METHOD → gui.server_events.parsers.VehicleRequirements.isAvailable (Runtime class dictionary)
- gui.server_events.parsers.VehicleRequirements — INHERITS → gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.parsers — IMPORTS → gui.server_events.conditions (Runtime module namespace reference)
- gui.server_events.parsers — IMPORTS → gui.server_events.formatters (Runtime module namespace reference)
- gui.server_events.parsers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.server_events.parsers — IMPORTS → typing (Runtime module namespace reference)
- gui.server_events.parsers — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:19Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 68 relationships.
