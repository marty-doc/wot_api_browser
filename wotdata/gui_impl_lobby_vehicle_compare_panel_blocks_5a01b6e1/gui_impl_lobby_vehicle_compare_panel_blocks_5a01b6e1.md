# gui.impl.lobby.vehicle_compare.panel_blocks runtime API

- Module: gui.impl.lobby.vehicle_compare.panel_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:44Z
- Symbols: 130
- Resources: 0

## Runtime symbols

### gui.impl.lobby.vehicle_compare.panel_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "Array", 
    "BaseBlock", 
    "BattleBoostersBlock", 
    "CompareBattleBoostersBlock", 
    "CompareCamouflageBlock", 
    "CompareConsumablesBlock", 
    "CompareOptDeviceBlock", 
    "CompareShellsBlock", 
    "CompareToggleAmmunitionSlot", 
    "CompareToggleShellAmmunitionSlot", 
    "ConsumablesBlock", 
    "IItemsCache", 
    "OptDeviceBlock", 
    "R", 
    "SpecializationModel", 
    "TankSetupConstants", 
    "_MIN_MECHANIC_PRIORITY", 
    "cmp_helpers", 
    "createShellMechanicsModels", 
    "dependency", 
    "fillViewModelsArray"
  ]
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.addArray

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.addBool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.addMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.addNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.addReal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.addResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.addString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.addViewModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.getValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.remove

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.removeValues

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "capacity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.Array.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.Array", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BaseBlock__updateSlotKeyName", 
    "_createAmmunitionSlot", 
    "_createSlots", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSectionLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateAmmunitionSlot", 
    "_updateEmptySlot", 
    "_updateSlotWithItem", 
    "_updateSlots", 
    "adapt", 
    "createBlock", 
    "updateBlock"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._BaseBlock__updateSlotKeyName

- Kind: method
- Signature: (self, model, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._createAmmunitionSlot

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._createSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._getSectionLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._updateAmmunitionSlot

- Kind: method
- Signature: (self, model, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._updateEmptySlot

- Kind: method
- Signature: (self, model, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "idx", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._updateSlots

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock.adapt

- Kind: method
- Signature: (self, viewModel, isFirst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock.updateBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getInstalled", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateOverlayAspects", 
    "_updateSlotWithItem", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock._updateOverlayAspects

- Kind: method
- Signature: (self, slotModel, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotModel", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "idx", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareBattleBoostersBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_updateSlotWithItem"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock"
  ]
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareBattleBoostersBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareBattleBoostersBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "idx", 
      "slotItem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_createSlots", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "createBlock", 
    "updateBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock._createSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock.updateBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareConsumablesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getKeySettings", 
    "_updateSlotWithItem"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock"
  ]
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareConsumablesBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareConsumablesBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareConsumablesBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "idx", 
      "slotItem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareOptDeviceBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_updateSlotWithItem", 
    "_updateSpecializations"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock"
  ]
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareOptDeviceBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareOptDeviceBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "idx", 
      "slotItem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareOptDeviceBlock._updateSpecializations

- Kind: method
- Signature: (self, slotModel, slotItem, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareOptDeviceBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotModel", 
      "slotItem", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CompareShellsBlock__itemsCache", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateSlotWithItem", 
    "createBlock", 
    "updateBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "idx", 
      "slotItem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock.updateBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/panel_blocks.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getIsLocked", 
    "getIsSelected", 
    "setIsLocked", 
    "setIsSelected"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot"
  ]
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/compare_toggle_ammunition_slot.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot.getIsLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/compare_toggle_ammunition_slot.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot.getIsSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/compare_toggle_ammunition_slot.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot.setIsLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/compare_toggle_ammunition_slot.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot.setIsSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/compare_toggle_ammunition_slot.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_initialize", 
    "getMechanics", 
    "getMechanicsType", 
    "setMechanics"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.compare_toggle_ammunition_slot.CompareToggleAmmunitionSlot"
  ]
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/compare_toggle_shell_ammunition_slot.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot.getMechanics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/compare_toggle_shell_ammunition_slot.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot.getMechanicsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/compare_toggle_shell_ammunition_slot.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot.setMechanics

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/compare_toggle_shell_ammunition_slot.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateOverlayAspects", 
    "_updateSlotWithItem", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

### gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock._updateOverlayAspects

- Kind: method
- Signature: (self, slotModel, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotModel", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "idx", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache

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

### gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache"
}

### gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache", 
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

### gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache", 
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

### gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache"
}

### gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache", 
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

### gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache", 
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

### gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache"
}

### gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_getSlot", 
    "_updateEmptySlot", 
    "_updateOverlayAspects", 
    "_updateSlotWithItem", 
    "_updateSpecializations", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

### gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._getSlot

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._updateEmptySlot

- Kind: method
- Signature: (self, model, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._updateOverlayAspects

- Kind: method
- Signature: (self, slotModel, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotModel", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "idx", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._updateSpecializations

- Kind: method
- Signature: (self, slotModel, slotItem, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotModel", 
      "slotItem", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EMPTY", 
    "_initialize", 
    "getIsClickable", 
    "getIsCorrect", 
    "getName", 
    "setIsClickable", 
    "setIsCorrect", 
    "setName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/specialization_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel.getIsClickable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/specialization_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel.getIsCorrect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/specialization_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/specialization_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel.setIsClickable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/specialization_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel.setIsCorrect

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/specialization_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/specialization_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.TankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_compare.panel_blocks.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel_blocks.TankSetupConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_constants.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks._MIN_MECHANIC_PRIORITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.vehicle_compare.panel_blocks.createShellMechanicsModels

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shellMechanicItems", 
      "minPriority"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.panel_blocks.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewModels", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 334, 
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

- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.addArray (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.addBool (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.addMap (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.addNumber (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.addReal (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.addResource (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.addString (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.addViewModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.getValue (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.invalidate (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.remove (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.removeValues (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.reserve (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.setArray (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.setBool (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.setMap (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.setNumber (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.setReal (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.setResource (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.setString (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.setViewModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.Array.transaction (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.Array — INHERITS → typing.Iterable (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._BaseBlock__updateSlotKeyName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._createAmmunitionSlot (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._createSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._getInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._getKeySettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._getLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._getSectionLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._getSectionName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._updateAmmunitionSlot (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._updateEmptySlot (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock._updateSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock.adapt (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock.createBlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock.updateBlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BaseBlock — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock._getInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock._getLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock._getSectionName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock._updateOverlayAspects (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock.createBlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.BattleBoostersBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareBattleBoostersBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareBattleBoostersBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareBattleBoostersBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock._createSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock._getInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock._getLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock._getSectionName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock.createBlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock.updateBlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareCamouflageBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareConsumablesBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareConsumablesBlock._getKeySettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareConsumablesBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareConsumablesBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareConsumablesBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareOptDeviceBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareOptDeviceBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareOptDeviceBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareOptDeviceBlock._updateSpecializations (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareOptDeviceBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock._getInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock._getLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock._getSectionName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock.createBlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock.updateBlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareShellsBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot.getIsLocked (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot.setIsLocked (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleAmmunitionSlot — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot.getMechanics (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot.getMechanicsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot.setMechanics (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.CompareToggleShellAmmunitionSlot — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.common.compare_toggle_ammunition_slot.CompareToggleAmmunitionSlot (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock._getInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock._getKeySettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock._getLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock._getSectionName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock._updateOverlayAspects (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock.createBlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.ConsumablesBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.panel_blocks.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._getInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._getLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._getSectionName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._getSlot (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._updateEmptySlot (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._updateOverlayAspects (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock._updateSpecializations (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock.createBlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.OptDeviceBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel.getIsClickable (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel.getIsCorrect (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel.getName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel.setIsClickable (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel.setIsCorrect (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel.setName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.SpecializationModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel_blocks.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel_blocks.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel_blocks.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel_blocks — IMPORTS → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.panel_blocks — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:44Z | runtime_introspection | Read-only REPL inventory: 130 symbols and 128 relationships.
