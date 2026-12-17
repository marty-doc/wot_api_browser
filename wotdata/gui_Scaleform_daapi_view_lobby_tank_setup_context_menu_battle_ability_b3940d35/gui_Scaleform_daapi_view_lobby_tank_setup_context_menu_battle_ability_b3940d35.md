# gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability runtime API

- Module: gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:35:25Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ActionsFactory", 
    "BaseEquipmentItemContextMenu", 
    "BaseEquipmentSlotContextMenu", 
    "BaseHangarEquipmentSlotContextMenu", 
    "BaseSetupModel", 
    "BattleAbilityItemContextMenu", 
    "BattleAbilitySlotContextMenu", 
    "CMLabel", 
    "HangarBattleAbilitySlotContextMenu", 
    "SequenceIDGenerator", 
    "TankSetupCMLabel", 
    "TankSetupConstants", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "option"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BaseEquipmentItemContextMenu__lobbyContext", 
    "_getOptionCustomData", 
    "_isVisible", 
    "_sqGen", 
    "_upgradeEquipment", 
    "putOnFirst", 
    "putOnSecond", 
    "putOnThird", 
    "select", 
    "showInfo", 
    "upgrade"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base_equipment.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base_equipment.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu._upgradeEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base_equipment.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu.putOnFirst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu.putOnSecond

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu.putOnThird

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu.select

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu.showInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu.upgrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BaseEquipmentSlotContextMenu__lobbyContext", 
    "_isVisible", 
    "_sqGen", 
    "_upgradeEquipment", 
    "putOnFirst", 
    "putOnSecond", 
    "putOnThird", 
    "showInfo", 
    "upgrade"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base_equipment.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu._upgradeEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base_equipment.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu.putOnFirst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu.putOnSecond

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu.putOnThird

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu.showInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu.upgrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_BaseHangarEquipmentSlotContextMenu__lobbyContext", 
    "_doPutOnAction", 
    "_getVehicle", 
    "_isVisible", 
    "_makePutOnAction", 
    "_postProcessLayoutAfterSwap", 
    "_putOnAction", 
    "_showInfo", 
    "_sqGen", 
    "_upgradeEquipment", 
    "putOnFirst", 
    "putOnSecond", 
    "putOnThird", 
    "showInfo", 
    "upgrade"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu._doPutOnAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base_equipment.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base_equipment.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu._makePutOnAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu._postProcessLayoutAfterSwap

- Kind: method
- Signature: (self, layout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layout"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base_equipment.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu._putOnAction

- Kind: method
- Signature: (self, onId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base_equipment.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu._showInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base_equipment.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu._upgradeEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base_equipment.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu.putOnFirst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu.putOnSecond

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu.putOnThird

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu.showInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu.upgrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "ADD_ONE_SLOT_ACTION", 
    "DECONSTRUCT_SLOT_ACTION", 
    "DEMOUNT_SLOT_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUPS_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUP_ACTION", 
    "DESTROY_SLOT_ACTION", 
    "DRAG_AND_DROP_SLOT_ACTION", 
    "RETURN_TO_STORAGE_ACTION", 
    "REVERT_SLOT_ACTION", 
    "SELECT_SLOT_ACTION", 
    "SHOW_INFO_SLOT_ACTION", 
    "SWAP_SLOTS_ACTION", 
    "UPGRADE_SLOT_ACTION", 
    "_initialize", 
    "dealPanel", 
    "filter", 
    "getDealPanelType", 
    "getFilterType", 
    "getSlots", 
    "getSlotsType", 
    "getSyncInitiator", 
    "getTabsType", 
    "onAutoRenewalChanged", 
    "onDealCancelled", 
    "onDealConfirmed", 
    "onFilterChanged", 
    "onFilterReset", 
    "onSlotAction", 
    "onTabChanged", 
    "setSlots", 
    "setSyncInitiator", 
    "tabs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilityItemContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getVehicleItems", 
    "_initFlashValues", 
    "_isVisible", 
    "_sqGen"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentItemContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilityItemContextMenu._getVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilityItemContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/battle_ability.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilityItemContextMenu._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilityItemContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/battle_ability.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilityItemContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilityItemContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/battle_ability.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getVehicleItems", 
    "_initFlashValues", 
    "_isVisible", 
    "_sqGen", 
    "takeOff"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentSlotContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu._getVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/battle_ability.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/battle_ability.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/battle_ability.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu.takeOff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.CMLabel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTIVATE", 
    "ADD_TO_COMPARE", 
    "BUY", 
    "BUY_MORE", 
    "CONVERT_BLUEPRINT", 
    "CONVERT_BLUEPRINT_MAX", 
    "DECONSTRUCT", 
    "EXCHANGE", 
    "GO_TO_COLLECTION", 
    "INFORMATION", 
    "NATION_CHANGE", 
    "PREVIEW", 
    "PREVIEW_CUSTOMIZATION", 
    "REMOVE", 
    "RESTORE", 
    "SALE_OPTION", 
    "SELL", 
    "SHOW_BLUEPRINT", 
    "SHOW_IN_HANGAR", 
    "STATS", 
    "UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_doPutOnAction", 
    "_getCopyVehicle", 
    "_getVehicleItems", 
    "_initFlashValues", 
    "_isVisible", 
    "_putOnAction", 
    "_sqGen", 
    "takeOff"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu._doPutOnAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu._getCopyVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/battle_ability.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu._getVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/battle_ability.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/battle_ability.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/battle_ability.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu._putOnAction

- Kind: method
- Signature: (self, onId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/battle_ability.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu.takeOff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.TankSetupCMLabel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DEMOUNT", 
    "DEMOUNT_FROM_SETUP", 
    "DEMOUNT_FROM_SETUPS", 
    "DESTROY", 
    "PUT_ON_FIRST", 
    "PUT_ON_LIST", 
    "PUT_ON_SECOND", 
    "PUT_ON_THIRD", 
    "SELECT", 
    "TAKE_OFF", 
    "UNLOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.TankSetupConstants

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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.TankSetupConstants", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.option

- Kind: function
- Signature: (order, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "order", 
      "label"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 40, 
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

- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu._upgradeEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu.putOnFirst (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu.putOnSecond (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu.putOnThird (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu.upgrade (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentItemContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu._upgradeEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu.putOnFirst (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu.putOnSecond (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu.putOnThird (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu.upgrade (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseEquipmentSlotContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu._doPutOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu._getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu._makePutOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu._postProcessLayoutAfterSwap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu._putOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu._showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu._upgradeEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu.putOnFirst (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu.putOnSecond (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu.putOnThird (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu.upgrade (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseHangarEquipmentSlotContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel.tabs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilityItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilityItemContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilityItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilityItemContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilityItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilityItemContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilityItemContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentItemContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu.takeOff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.BattleAbilitySlotContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.CMLabel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu._doPutOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu._getCopyVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu._putOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu.takeOff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.HangarBattleAbilitySlotContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.TankSetupCMLabel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.TankSetupConstants — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.TankSetupConstants._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_ability — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:35:25Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 73 relationships.
