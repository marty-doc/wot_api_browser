# uilogging.easy_tank_equip.loggers runtime API

- Module: uilogging.easy_tank_equip.loggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:58Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### uilogging.easy_tank_equip.loggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "EasyTankEquipLogActions", 
    "EasyTankEquipLogItems", 
    "EasyTankEquipLogger", 
    "EasyTankEquipSwapInitiators", 
    "FEATURE", 
    "LOGGING_ITEMS_MAP", 
    "MetricsLogger", 
    "ProposalType", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "json"
  ]
}

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CLICK", 
    "CLOSE", 
    "OPEN", 
    "SWAP_SLOTS", 
    "SWITCH_PRESET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogItems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "APPLY_BUTTON", 
    "CANCEL_BUTTON", 
    "CONSUMABLES", 
    "CREW", 
    "MAIN_VIEW", 
    "OPT_DEVICES", 
    "SHELLS", 
    "STYLES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IDS_KEY", 
    "PRESET_NUMBER_KEY", 
    "STATUS_KEY", 
    "createCardInfo", 
    "onCancel", 
    "onSwapSlots", 
    "onSwitchPreset", 
    "onViewClose", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.createCardInfo

- Kind: method
- Signature: (self, status, presetNumber, ids)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.easy_tank_equip.loggers.EasyTankEquipLogger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "status", 
      "presetNumber", 
      "ids"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/easy_tank_equip/loggers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.easy_tank_equip.loggers.EasyTankEquipLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/easy_tank_equip/loggers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onSwapSlots

- Kind: method
- Signature: (self, proposalType, isDndUsed, firstSlotNumber, secondSlotNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.easy_tank_equip.loggers.EasyTankEquipLogger", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proposalType", 
      "isDndUsed", 
      "firstSlotNumber", 
      "secondSlotNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/easy_tank_equip/loggers.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onSwitchPreset

- Kind: method
- Signature: (self, proposalType, fromPresetNumber, toPresetNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.easy_tank_equip.loggers.EasyTankEquipLogger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "proposalType", 
      "fromPresetNumber", 
      "toPresetNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/easy_tank_equip/loggers.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onViewClose

- Kind: method
- Signature: (self, isApplyBtnClicked, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.easy_tank_equip.loggers.EasyTankEquipLogger", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isApplyBtnClicked", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/easy_tank_equip/loggers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onViewOpen

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.easy_tank_equip.loggers.EasyTankEquipLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/easy_tank_equip/loggers.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.easy_tank_equip.loggers.EasyTankEquipSwapInitiators

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DRAG_AND_DROP", 
    "SWAP_BUTTON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.easy_tank_equip.loggers.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.easy_tank_equip.loggers.MetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### uilogging.easy_tank_equip.loggers.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.easy_tank_equip.loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.easy_tank_equip.loggers.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.easy_tank_equip.loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.easy_tank_equip.loggers.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.easy_tank_equip.loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel", 
      "timeLimit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20", 
      "0.0"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.easy_tank_equip.loggers.ProposalType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CONSUMABLES", 
    "CREW", 
    "NONE", 
    "OPT_DEVICES", 
    "SHELLS", 
    "STYLES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.easy_tank_equip.loggers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- uilogging.easy_tank_equip.loggers.EasyTankEquipLogActions — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogItems — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogItems — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogger — DECLARES_METHOD → uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.createCardInfo (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogger — DECLARES_METHOD → uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onCancel (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogger — DECLARES_METHOD → uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onSwapSlots (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogger — DECLARES_METHOD → uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onSwitchPreset (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogger — DECLARES_METHOD → uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onViewClose (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogger — DECLARES_METHOD → uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onViewOpen (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers.EasyTankEquipSwapInitiators — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers.EasyTankEquipSwapInitiators — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers.MetricsLogger — DECLARES_METHOD → uilogging.easy_tank_equip.loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.MetricsLogger — DECLARES_METHOD → uilogging.easy_tank_equip.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.MetricsLogger — DECLARES_METHOD → uilogging.easy_tank_equip.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.MetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers.ProposalType — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers — IMPORTS → json (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:58Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 19 relationships.
