# grinch.gui.impl.battle.abilities_panel_ctrl runtime API

- Module: grinch.gui.impl.battle.abilities_panel_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:12Z
- Symbols: 91
- Resources: 0

## Runtime symbols

### grinch.gui.impl.battle.abilities_panel_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ABILITY_COMMANDS", 
    "AbilitiesPanelCtrl", 
    "AbilityModel", 
    "AbilityTypeEnum", 
    "CommandMapping", 
    "EQUIPMENT_STAGES", 
    "EventsHandler", 
    "GrinchAbilities", 
    "GrinchShells", 
    "IBattleSessionProvider", 
    "TYPE_CHECKING", 
    "_ABILITY_TYPE_BY_EQUIP_NAME", 
    "_AMMO_COUNT", 
    "_AMMO_START_IDX", 
    "_EQUIPMENT_COUNT", 
    "_EQUIPMENT_START_IDX", 
    "_NO_BINDING", 
    "_SHELL_TYPE_BY_SHELL_NAME", 
    "_TOTAL_PANEL_SLOTS", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getReadableKey", 
    "logging"
  ]
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_getAmmoIdx", 
    "_getEquipmentIdx", 
    "_getEvents", 
    "_getKeyString", 
    "_initModel", 
    "_onClearEquipmentTimers", 
    "_onEquipmentAdded", 
    "_onEquipmentUpdated", 
    "_onGunReloadTimeSet", 
    "_onMappingChanged", 
    "_onShellsAdded", 
    "_updateAbilityModel", 
    "dispose", 
    "sessionProvider", 
    "viewModel"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._getAmmoIdx

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._getEquipmentIdx

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._getKeyString

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._initModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onClearEquipmentTimers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onEquipmentAdded

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "item"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onEquipmentUpdated

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "item"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onGunReloadTimeSet

- Kind: method
- Signature: (self, intCD, state, skipAutoLoader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "state", 
      "skipAutoLoader"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onMappingChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onShellsAdded

- Kind: method
- Signature: (self, intCD, descriptor, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "descriptor"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._updateAbilityModel

- Kind: method
- Signature: (self, idx, updateFunc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "updateFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl"
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getDuration", 
    "getIsActive", 
    "getIsEnabled", 
    "getIsTargeting", 
    "getKeyBind", 
    "getReloadTime", 
    "getReloadTimeLeft", 
    "getType", 
    "setDuration", 
    "setIsActive", 
    "setIsEnabled", 
    "setIsTargeting", 
    "setKeyBind", 
    "setReloadTime", 
    "setReloadTimeLeft", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getIsTargeting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getKeyBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getReloadTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getReloadTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setDuration

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setIsActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setIsTargeting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setKeyBind

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setReloadTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setReloadTimeLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityTypeEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BLIZZARD", 
    "DART", 
    "HEAL", 
    "JUMP", 
    "MISSILES", 
    "NONE", 
    "RAGE", 
    "RAM", 
    "REPAIRKIT", 
    "SHELLASSAULT", 
    "SHELLCARRIER", 
    "SHELLSUPPORT", 
    "SONAR", 
    "STEALTH", 
    "TURRET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.battle.abilities_panel_ctrl.EQUIPMENT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### grinch.gui.impl.battle.abilities_panel_ctrl.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.EQUIPMENT_STAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.abilities_panel_ctrl.GrinchAbilities

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "GRINCH_BLIZZARD", 
    "GRINCH_DART", 
    "GRINCH_HEAL", 
    "GRINCH_JUMP", 
    "GRINCH_MISSILES", 
    "GRINCH_RAGE", 
    "GRINCH_RAM", 
    "GRINCH_REPAIR_KIT", 
    "GRINCH_SONAR", 
    "GRINCH_STEALTH", 
    "GRINCH_TURRET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.abilities_panel_ctrl.GrinchShells

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "SHELL_ASSAULT", 
    "SHELL_CARRIER", 
    "SHELL_SUPPORT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider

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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider", 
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

### grinch.gui.impl.battle.abilities_panel_ctrl.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.gui.impl.battle.abilities_panel_ctrl._AMMO_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch.gui.impl.battle.abilities_panel_ctrl._AMMO_START_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch.gui.impl.battle.abilities_panel_ctrl._EQUIPMENT_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch.gui.impl.battle.abilities_panel_ctrl._EQUIPMENT_START_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch.gui.impl.battle.abilities_panel_ctrl._NO_BINDING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.impl.battle.abilities_panel_ctrl._TOTAL_PANEL_SLOTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch.gui.impl.battle.abilities_panel_ctrl._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### grinch.gui.impl.battle.abilities_panel_ctrl.getReadableKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/key_mapping.py", 
    "first_line": 217, 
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

- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._getAmmoIdx (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._getEquipmentIdx (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._getKeyString (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._initModel (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onClearEquipmentTimers (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onEquipmentAdded (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onEquipmentUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onGunReloadTimeSet (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onMappingChanged (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onShellsAdded (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._updateAbilityModel (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl — DECLARES_PROPERTY → grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl.viewModel (Runtime property descriptor)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel._initialize (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getDuration (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getIsActive (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getIsEnabled (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getIsTargeting (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getKeyBind (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getReloadTime (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getReloadTimeLeft (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getType (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setDuration (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setIsActive (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setIsEnabled (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setIsTargeting (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setKeyBind (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setReloadTime (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setReloadTimeLeft (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setType (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityTypeEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.abilities_panel_ctrl.EQUIPMENT_STAGES — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._getCallbacks (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._getRestrictions (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._subscribe (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._unsubscribe (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.abilities_panel_ctrl.GrinchAbilities — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.abilities_panel_ctrl.GrinchShells — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.abilities_panel_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.impl.battle.abilities_panel_ctrl — IMPORTS → CommandMapping (Runtime module namespace reference)
- grinch.gui.impl.battle.abilities_panel_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.battle.abilities_panel_ctrl — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:12Z | runtime_introspection | Read-only REPL inventory: 91 symbols and 84 relationships.
