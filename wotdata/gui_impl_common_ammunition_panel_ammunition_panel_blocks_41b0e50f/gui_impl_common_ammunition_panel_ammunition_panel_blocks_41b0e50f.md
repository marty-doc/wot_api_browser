# gui.impl.common.ammunition_panel.ammunition_panel_blocks runtime API

- Module: gui.impl.common.ammunition_panel.ammunition_panel_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:07Z
- Symbols: 293
- Resources: 0

## Runtime symbols

### gui.impl.common.ammunition_panel.ammunition_panel_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "Array", 
    "BaseAmmunitionSlot", 
    "BaseBlock", 
    "BattleAbilitiesBlock", 
    "BattleAbilityAmmunitionSlot", 
    "BattleBoostersBlock", 
    "ConsumablesBlock", 
    "EMPTY_NAME", 
    "FLBattleReservesModifier", 
    "IBattleSessionProvider", 
    "IEpicBattleMetaGameController", 
    "ItemHighlightTypes", 
    "KeyboardSetting", 
    "NONE_ID", 
    "OptDeviceAmmunitionSlot", 
    "OptDeviceBlock", 
    "PLAYER_RANK", 
    "R", 
    "ShellAmmunitionSlot", 
    "ShellsBlock", 
    "SlotCategories", 
    "SpecializationModel", 
    "TankSetupConstants", 
    "_MIN_MECHANIC_PRIORITY", 
    "absolute_import", 
    "backport", 
    "createShellMechanicsModels", 
    "dependency", 
    "fillViewModelsArray", 
    "getCategoriesMask", 
    "searchRankForSlot", 
    "typing"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array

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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addArray

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addBool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addReal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addViewModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.getValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.remove

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.removeValues

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_initialize", 
    "getCategoryImgSource", 
    "getHighlightType", 
    "getIconName", 
    "getId", 
    "getImageName", 
    "getImageSource", 
    "getIntCD", 
    "getIsInstalled", 
    "getIsMountedMoreThanOne", 
    "getItemInstalledSetupIdx", 
    "getKeyName", 
    "getOverlayType", 
    "getWithAttention", 
    "setCategoryImgSource", 
    "setHighlightType", 
    "setIconName", 
    "setId", 
    "setImageName", 
    "setImageSource", 
    "setIntCD", 
    "setIsInstalled", 
    "setIsMountedMoreThanOne", 
    "setItemInstalledSetupIdx", 
    "setKeyName", 
    "setOverlayType", 
    "setWithAttention"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getCategoryImgSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getHighlightType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getImageName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getImageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getIsInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getIsMountedMoreThanOne

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getItemInstalledSetupIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getKeyName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getWithAttention

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setCategoryImgSource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setHighlightType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setImageName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setImageSource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setIsInstalled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setIsMountedMoreThanOne

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setItemInstalledSetupIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setKeyName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setWithAttention

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/base_ammunition_slot.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock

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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._BaseBlock__updateSlotKeyName

- Kind: method
- Signature: (self, model, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._createAmmunitionSlot

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._createSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getSectionLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._updateAmmunitionSlot

- Kind: method
- Signature: (self, model, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._updateEmptySlot

- Kind: method
- Signature: (self, model, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._updateSlots

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock.adapt

- Kind: method
- Signature: (self, viewModel, isFirst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock.updateBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleAbilitiesBlock__epicMetaGameCtrl", 
    "_BattleAbilitiesBlock__sessionProvider", 
    "_RANK", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_getSlotCategoryName", 
    "_setRankIcon", 
    "_updateSlotWithItem", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getSlotCategoryName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._setRankIcon

- Kind: method
- Signature: (self, model, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock", 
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
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock", 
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
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getLevel", 
    "getRank", 
    "setLevel", 
    "setRank"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/battle_ability_ammunition_slot.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/battle_ability_ammunition_slot.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/battle_ability_ammunition_slot.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/battle_ability_ammunition_slot.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot.setRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/battle_ability_ammunition_slot.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock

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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._updateOverlayAspects

- Kind: method
- Signature: (self, slotModel, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock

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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._updateOverlayAspects

- Kind: method
- Signature: (self, slotModel, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.EMPTY_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.FLBattleReservesModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FAST", 
    "RANDOM", 
    "STANDARD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skillIDArray", 
      "vehicleCD", 
      "callback", 
      "classVehs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showDefaultTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ItemHighlightTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_REPLACE", 
    "BUILT_IN_EQUIPMENT", 
    "EMPTY", 
    "EQUIPMENT_PLUS", 
    "INCOMPATIBLE_EQUIPMENT", 
    "MODERNIZED", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "OPTIONAL_DEVICE", 
    "POST_PROGRESSION_MODIFICATION", 
    "PROGRESSION_STYLE_UPGRADED", 
    "TROPHY", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ItemHighlightTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ItemHighlightTypes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/constants/item_highlight_types.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_get", 
    "_getDefault", 
    "_set", 
    "app", 
    "getCurrentMapping", 
    "getDefaultValue", 
    "getKeyName", 
    "setSystemValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.ControlSetting"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting._get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 2397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting._getDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 2382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting._set

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 2394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.getCurrentMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 2415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.getDefaultValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 2387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.getKeyName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 2391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.setSystemValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 2400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.NONE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getActiveSpecsMask", 
    "getIsIncompatible", 
    "getLevel", 
    "getSpecializationsType", 
    "setActiveSpecsMask", 
    "setIsIncompatible", 
    "setLevel", 
    "specializations"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/opt_device_ammunition_slot.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.getActiveSpecsMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/opt_device_ammunition_slot.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.getIsIncompatible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/opt_device_ammunition_slot.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/opt_device_ammunition_slot.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.getSpecializationsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/opt_device_ammunition_slot.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.setActiveSpecsMask

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/opt_device_ammunition_slot.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.setIsIncompatible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/opt_device_ammunition_slot.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/opt_device_ammunition_slot.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.specializations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock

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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getSlot

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._updateEmptySlot

- Kind: method
- Signature: (self, model, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._updateOverlayAspects

- Kind: method
- Signature: (self, slotModel, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._updateSpecializations

- Kind: method
- Signature: (self, slotModel, slotItem, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.PLAYER_RANK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CAPTAIN", 
    "DEFAULT_RANK", 
    "GENERAL", 
    "LIEUTENANT", 
    "MAJOR", 
    "MAX_RANK", 
    "NAMES", 
    "NO_RANK", 
    "PRIVATE", 
    "RANK_BY_NAME", 
    "SERGEANT", 
    "getPlayerRankByName"
  ], 
  "bases": []
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.PLAYER_RANK.getPlayerRankByName

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.PLAYER_RANK", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getCount", 
    "getIsInfinity", 
    "getMechanics", 
    "getMechanicsType", 
    "setCount", 
    "setIsInfinity", 
    "setMechanics"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/shell_ammunition_slot.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/shell_ammunition_slot.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.getIsInfinity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/shell_ammunition_slot.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.getMechanics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/shell_ammunition_slot.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.getMechanicsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/shell_ammunition_slot.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.setCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/shell_ammunition_slot.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.setIsInfinity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/shell_ammunition_slot.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.setMechanics

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/shell_ammunition_slot.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ShellsBlock__isAmmoNotFull", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getKeySettings", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._ShellsBlock__isAmmoNotFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock", 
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
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock.updateBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SlotCategories

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel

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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.getIsClickable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.getIsCorrect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.setIsClickable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.setIsCorrect

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.TankSetupConstants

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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.TankSetupConstants", 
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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks._MIN_MECHANIC_PRIORITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.createShellMechanicsModels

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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.fillViewModelsArray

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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.getCategoriesMask

- Kind: function
- Signature: (categories)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "categories"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.searchRankForSlot

- Kind: function
- Signature: (slotIdx, slotEventsConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slotIdx", 
      "slotEventsConfig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/helpers/epic_game.py", 
    "first_line": 1, 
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

- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addArray (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addBool (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addMap (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addNumber (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addReal (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addResource (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addString (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addViewModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.clear (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.getValue (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.invalidate (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.remove (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.removeValues (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.reserve (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setArray (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setBool (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setMap (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setNumber (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setReal (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setResource (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setString (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setViewModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.transaction (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array — INHERITS → typing.Iterable (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getCategoryImgSource (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getHighlightType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getIconName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getId (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getImageName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getImageSource (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getIntCD (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getIsInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getIsMountedMoreThanOne (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getItemInstalledSetupIdx (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getKeyName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getOverlayType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getWithAttention (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setCategoryImgSource (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setHighlightType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setIconName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setId (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setImageName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setImageSource (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setIntCD (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setIsInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setIsMountedMoreThanOne (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setItemInstalledSetupIdx (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setKeyName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setOverlayType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setWithAttention (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._BaseBlock__updateSlotKeyName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._createAmmunitionSlot (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._createSlots (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getKeySettings (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getSectionLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getSectionName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._updateAmmunitionSlot (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._updateEmptySlot (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._updateSlots (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock.adapt (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock.createBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock.updateBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getKeySettings (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getSectionName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getSlotCategoryName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._setRankIcon (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock.createBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot.getLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot.getRank (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot.setLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot.setRank (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._getInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._getLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._getSectionName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._updateOverlayAspects (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock.createBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getKeySettings (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getSectionName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._updateOverlayAspects (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock.createBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.FLBattleReservesModifier — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ItemHighlightTypes — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ItemHighlightTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting._get (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting._getDefault (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting._set (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.getCurrentMapping (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.getDefaultValue (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.getKeyName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.setSystemValue (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting — DECLARES_PROPERTY → gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.app (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting — INHERITS → account_helpers.settings_core.options.ControlSetting (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.getActiveSpecsMask (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.getIsIncompatible (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.getLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.getSpecializationsType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.setActiveSpecsMask (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.setIsIncompatible (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.setLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot — DECLARES_PROPERTY → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.specializations (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getSectionName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getSlot (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._updateEmptySlot (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._updateOverlayAspects (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._updateSpecializations (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock.createBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.PLAYER_RANK — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.PLAYER_RANK.getPlayerRankByName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.getCount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.getIsInfinity (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.getMechanics (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.getMechanicsType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.setCount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.setIsInfinity (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.setMechanics (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._ShellsBlock__isAmmoNotFull (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getKeySettings (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getSectionName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock.createBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock.updateBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SlotCategories — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.getIsClickable (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.getIsCorrect (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.getName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.setIsClickable (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.setIsCorrect (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.setName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.TankSetupConstants — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_panel_blocks.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:07Z | runtime_introspection | Read-only REPL inventory: 293 symbols and 288 relationships.
