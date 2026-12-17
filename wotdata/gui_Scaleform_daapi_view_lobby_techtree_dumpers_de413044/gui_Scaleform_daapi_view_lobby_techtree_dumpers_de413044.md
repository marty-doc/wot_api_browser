# gui.Scaleform.daapi.view.lobby.techtree.dumpers runtime API

- Module: gui.Scaleform.daapi.view.lobby.techtree.dumpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:35:33Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.techtree.dumpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "NODE_STATE_FLAGS", 
    "NationObjDumper", 
    "ResearchBaseDumper", 
    "ResearchItemsObjDumper", 
    "SelectedNation", 
    "TechTreeFormatters", 
    "VehicleClassInfo", 
    "_BaseDumper", 
    "absolute_import", 
    "g_techTreeDP", 
    "gui", 
    "i18n"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.NODE_STATE_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ACTION", 
    "ANNOUNCEMENT", 
    "AUTO_UNLOCKED", 
    "BLUEPRINT", 
    "CAN_SELL", 
    "CAN_TRADE_IN", 
    "CAN_TRADE_OFF", 
    "COLLECTIBLE", 
    "COLLECTIBLE_ACTION", 
    "DASHED", 
    "ELITE", 
    "ENOUGH_MONEY", 
    "ENOUGH_XP", 
    "HAS_TECH_TREE_EVENT", 
    "INSTALLED", 
    "IN_INVENTORY", 
    "LAST_2_BUY", 
    "LOCKED", 
    "NEXT_2_UNLOCK", 
    "NOT_CLICKABLE", 
    "PREMIUM", 
    "PURCHASE_DISABLED", 
    "RENT_AVAILABLE", 
    "RESTORE_AVAILABLE", 
    "SELECTED", 
    "TECH_TREE_EVENT_DISCOUNT_ONLY", 
    "UNLOCKED", 
    "VEHICLE_CAN_BE_CHANGED", 
    "VEHICLE_IN_RENT", 
    "VEHICLE_RENTAL_IS_OVER", 
    "WAS_IN_BATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEBUG_ITEMS", 
    "_NationObjDumper__getTooltipString", 
    "_getVehicleData", 
    "clear", 
    "dump"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper._NationObjDumper__getTooltipString

- Kind: method
- Signature: (self, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "node"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/dumpers.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper._getVehicleData

- Kind: method
- Signature: (self, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "node"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/dumpers.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "full"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/dumpers.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper.dump

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/dumpers.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDefaultCacheObj", 
    "_getItemData", 
    "clear", 
    "dump", 
    "invalidateCachedItemData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper._getDefaultCacheObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/dumpers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper._getItemData

- Kind: method
- Signature: (self, node, rootItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "node", 
      "rootItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/dumpers.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "full"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/dumpers.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper.dump

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/dumpers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper.invalidateCachedItemData

- Kind: method
- Signature: (self, sectionName, idx, node, rootItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "sectionName", 
      "idx", 
      "node", 
      "rootItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/dumpers.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_fillCacheSection", 
    "_getDefaultCacheObj", 
    "_getExtraInfo", 
    "_getItemData", 
    "clear", 
    "dump"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper._fillCacheSection

- Kind: method
- Signature: (self, sectionName, data, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sectionName", 
      "data", 
      "items"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/dumpers.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper._getDefaultCacheObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/dumpers.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper._getExtraInfo

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/dumpers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper._getItemData

- Kind: method
- Signature: (self, node, rootItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "node", 
      "rootItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/dumpers.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "full"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/dumpers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper.dump

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/dumpers.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SelectedNation__index", 
    "byDefault", 
    "clear", 
    "getIndex", 
    "getName", 
    "select"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation.byDefault

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation.getIndex

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation.getName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation.select

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.TechTreeFormatters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TechTreeFormatters__getDateTimeText", 
    "getActionInfoStr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.TechTreeFormatters._TechTreeFormatters__getDateTimeText

- Kind: method
- Signature: (dateTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.TechTreeFormatters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dateTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/event_helpers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.TechTreeFormatters.getActionInfoStr

- Kind: method
- Signature: (title, finishTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.TechTreeFormatters", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "title", 
      "finishTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/event_helpers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.VehicleClassInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_VehicleClassInfo__info", 
    "clear", 
    "getInfoByTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.VehicleClassInfo.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.VehicleClassInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers.VehicleClassInfo.getInfoByTags

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers.VehicleClassInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_cache", 
    "_vClassInfo", 
    "clear", 
    "dump"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "full"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/dumpers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper.dump

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/dumpers.py", 
    "first_line": 29, 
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

- gui.Scaleform.daapi.view.lobby.techtree.dumpers.NODE_STATE_FLAGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper._NationObjDumper__getTooltipString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper._getVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper.dump (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.NationObjDumper — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper._getDefaultCacheObj (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper._getItemData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper.dump (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper.invalidateCachedItemData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper._fillCacheSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper._getDefaultCacheObj (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper._getExtraInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper._getItemData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper.dump (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchBaseDumper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation.byDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation.getIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.SelectedNation — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.TechTreeFormatters — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.TechTreeFormatters._TechTreeFormatters__getDateTimeText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.TechTreeFormatters — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.TechTreeFormatters.getActionInfoStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.TechTreeFormatters — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.VehicleClassInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.VehicleClassInfo.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.VehicleClassInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers.VehicleClassInfo.getInfoByTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers.VehicleClassInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper.dump (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers — IMPORTS → gui (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.dumpers — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:35:33Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 36 relationships.
