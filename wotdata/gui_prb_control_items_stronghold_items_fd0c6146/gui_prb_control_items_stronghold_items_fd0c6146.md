# gui.prb_control.items.stronghold_items runtime API

- Module: gui.prb_control.items.stronghold_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:03Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### gui.prb_control.items.stronghold_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "ARTILLERY_COMMANDER", 
    "ARTILLERY_STRIKE", 
    "BATTLE_TYPE_SORTIE", 
    "BOOST_TYPE", 
    "HEAVYTRUCKS_TYPE", 
    "HIGH_CAPACITY_TRANSPORT", 
    "INSPIRATION", 
    "INSPIRE_COMMANDER", 
    "LOG_ERROR", 
    "ONE_HOUR", 
    "ONE_MINUTE", 
    "REQUISITION", 
    "REQUISITION_TYPE", 
    "RESERVE_ITEMS", 
    "RESERVE_SORTIE_ORDER", 
    "RESERVE_STRONGHOLD_ORDER", 
    "SUPPORT_ORDER", 
    "SUPPORT_TYPE", 
    "StrongholdData", 
    "StrongholdSettings", 
    "StrongholdUnitStats", 
    "UNIT_ROLE", 
    "UNIT_ROLE_BY_RESERVE_TYPE", 
    "_OldStrongholdDataProxyScheme", 
    "_OldStrongholdDataScheme", 
    "_StrongholdDataScheme", 
    "_logger", 
    "isEnemyBattleIndex", 
    "itertools", 
    "logging", 
    "namedtuple", 
    "typing"
  ]
}

### gui.prb_control.items.stronghold_items.ARTILLERY_COMMANDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prb_control.items.stronghold_items.ARTILLERY_STRIKE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prb_control.items.stronghold_items.BATTLE_TYPE_SORTIE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prb_control.items.stronghold_items.BOOST_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prb_control.items.stronghold_items.HEAVYTRUCKS_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prb_control.items.stronghold_items.HIGH_CAPACITY_TRANSPORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prb_control.items.stronghold_items.INSPIRATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prb_control.items.stronghold_items.INSPIRE_COMMANDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prb_control.items.stronghold_items.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.items.stronghold_items.ONE_HOUR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.items.stronghold_items.ONE_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.items.stronghold_items.REQUISITION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prb_control.items.stronghold_items.REQUISITION_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prb_control.items.stronghold_items.SUPPORT_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prb_control.items.stronghold_items.StrongholdData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "StrongholdDataHeader", 
    "StrongholdDataReserve", 
    "StrongholdDataState", 
    "StrongholdDataTimer", 
    "getHeader", 
    "getReadyButtonEnabled", 
    "getReserve", 
    "getState", 
    "getTimer", 
    "setHeader", 
    "setReadyButtonEnabled", 
    "setReserve", 
    "setState", 
    "setTimer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.stronghold_items.StrongholdData.getHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdData.getReadyButtonEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdData.getReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdData.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 706, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdData.getTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdData.setHeader

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdData.setReadyButtonEnabled

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdData.setReserve

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdData.setState

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdData.setTimer

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_StrongholdSettings__makeDiff", 
    "_StrongholdSettings__setData", 
    "_StrongholdSettings__setHeader", 
    "_StrongholdSettings__setReadyButtonEnabled", 
    "_StrongholdSettings__setReserve", 
    "_StrongholdSettings__setState", 
    "_StrongholdSettings__setTimer", 
    "_StrongholdSettings__strongholdDataProxy", 
    "_StrongholdSettings__validateData", 
    "clearSelectedReserves", 
    "fini", 
    "forceCleanData", 
    "getData", 
    "getHeader", 
    "getReserve", 
    "getReserveOrder", 
    "getSlotsInPlayersMatching", 
    "getState", 
    "getTimer", 
    "init", 
    "isFirstBattle", 
    "isPlayersMatchingAvailable", 
    "isSortie", 
    "isStrongholdUnitFreezed", 
    "isValid", 
    "updateData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__makeDiff

- Kind: method
- Signature: (self, newRawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newRawData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setData

- Kind: method
- Signature: (self, newRawData, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newRawData", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setReadyButtonEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__strongholdDataProxy

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__validateData

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings.clearSelectedReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings.forceCleanData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings.getHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings.getReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings.getReserveOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings.getSlotsInPlayersMatching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings.getTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings.isFirstBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings.isPlayersMatchingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings.isSortie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings.isStrongholdUnitFreezed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdSettings.updateData

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdUnitStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

UnitStats(readyCount, occupiedSlotsCount, openedSlotsCount, freeSlotsCount, curTotalLevel, levelsSeq, clanMembersInRoster, legionariesInRoster, playersMatchingSlotsCount)

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "clanMembersInRoster", 
    "curTotalLevel", 
    "freeSlotsCount", 
    "legionariesInRoster", 
    "levelsSeq", 
    "occupiedSlotsCount", 
    "openedSlotsCount", 
    "playersMatchingSlotsCount", 
    "readyCount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.items.stronghold_items.StrongholdUnitStats._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdUnitStats._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new UnitStats object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.StrongholdUnitStats._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new UnitStats object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.clanMembersInRoster

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.curTotalLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.freeSlotsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.legionariesInRoster

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.levelsSeq

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.occupiedSlotsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.openedSlotsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.playersMatchingSlotsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.readyCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

### gui.prb_control.items.stronghold_items.UNIT_ROLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ADD_REMOVE_MEMBERS", 
    "AUTO_SEARCH", 
    "CAN_LEAD", 
    "CAN_USE_BOOST_EQUIPMENTS", 
    "CAN_USE_EXTRA_EQUIPMENTS", 
    "CHANGE_LEADERSHIP", 
    "CHANGE_ROSTER", 
    "COMMANDER_UPDATES", 
    "CREATOR", 
    "DEFAULT", 
    "INVITED", 
    "INVITE_KICK_PLAYERS", 
    "IN_ARENA", 
    "IN_AUTO_SEARCH", 
    "LEGIONARY", 
    "MANAGER", 
    "NON_IDLE", 
    "NO_LEGIONARY_CANDIDATES", 
    "OFFLINE", 
    "PRE_ARENA", 
    "SELF_ONLY", 
    "SELF_UNLOCKED", 
    "SOCIAL_ROLES", 
    "START_STOP_BATTLE"
  ], 
  "bases": []
}

### gui.prb_control.items.stronghold_items._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.prb_control.items.stronghold_items.isEnemyBattleIndex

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/stronghold_items.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.stronghold_items.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.items.stronghold_items.StrongholdData — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdData.getHeader (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdData.getReadyButtonEnabled (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdData.getReserve (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdData.getState (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdData.getTimer (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdData.setHeader (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdData.setReadyButtonEnabled (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdData.setReserve (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdData.setState (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdData.setTimer (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__makeDiff (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setData (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setHeader (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setReadyButtonEnabled (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setReserve (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setState (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setTimer (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__strongholdDataProxy (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__validateData (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings.clearSelectedReserves (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings.fini (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings.forceCleanData (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings.getData (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings.getHeader (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings.getReserve (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings.getReserveOrder (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings.getSlotsInPlayersMatching (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings.getState (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings.getTimer (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings.init (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings.isFirstBattle (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings.isPlayersMatchingAvailable (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings.isSortie (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings.isStrongholdUnitFreezed (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings.isValid (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdSettings.updateData (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdUnitStats._asdict (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdUnitStats._make (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats — DECLARES_METHOD → gui.prb_control.items.stronghold_items.StrongholdUnitStats._replace (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats — DECLARES_PROPERTY → gui.prb_control.items.stronghold_items.StrongholdUnitStats.clanMembersInRoster (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats — DECLARES_PROPERTY → gui.prb_control.items.stronghold_items.StrongholdUnitStats.curTotalLevel (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats — DECLARES_PROPERTY → gui.prb_control.items.stronghold_items.StrongholdUnitStats.freeSlotsCount (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats — DECLARES_PROPERTY → gui.prb_control.items.stronghold_items.StrongholdUnitStats.legionariesInRoster (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats — DECLARES_PROPERTY → gui.prb_control.items.stronghold_items.StrongholdUnitStats.levelsSeq (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats — DECLARES_PROPERTY → gui.prb_control.items.stronghold_items.StrongholdUnitStats.occupiedSlotsCount (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats — DECLARES_PROPERTY → gui.prb_control.items.stronghold_items.StrongholdUnitStats.openedSlotsCount (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats — DECLARES_PROPERTY → gui.prb_control.items.stronghold_items.StrongholdUnitStats.playersMatchingSlotsCount (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats — DECLARES_PROPERTY → gui.prb_control.items.stronghold_items.StrongholdUnitStats.readyCount (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.items.stronghold_items — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.items.stronghold_items — IMPORTS → itertools (Runtime module namespace reference)
- gui.prb_control.items.stronghold_items — IMPORTS → logging (Runtime module namespace reference)
- gui.prb_control.items.stronghold_items — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:03Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 55 relationships.
