# comp7_light.gui.impl.lobby.role_skill_slot_presenter runtime API

- Module: comp7_light.gui.impl.lobby.role_skill_slot_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:17Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.role_skill_slot_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMP7_LIGHT_TOOLTIPS", 
    "Comp7LightRoleSkillSlotPresenter", 
    "IComp7LightController", 
    "RoleSkillSlotPresenter", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.COMP7_LIGHT_TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_LIGHT_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_LIGHT_CALENDAR_DAY_INFO", 
    "COMP7_LIGHT_LOBBY_SET", 
    "COMP7_LIGHT_ROLE_SKILL_LOBBY_TOOLTIP", 
    "COMP7_LIGHT_SELECTOR_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Comp7LightRoleSkillSlotPresenter__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_modeController", 
    "_roleSkillTooltipId"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
  ]
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter"
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter._roleSkillTooltipId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter"
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_RoleSkillSlotPresenter__getCurrentVehicleRoleEquipmentKey", 
    "_RoleSkillSlotPresenter__getCurrentVehicleRoleSkill", 
    "_RoleSkillSlotPresenter__getCurrentVehicleRoleSkillLevel", 
    "_RoleSkillSlotPresenter__updateRoleSkillSlot", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getVehicle", 
    "_modeController", 
    "_onLoading", 
    "_roleSkillTooltipId", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleEquipmentKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/role_skill_slot_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/role_skill_slot_presenter.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleSkillLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/role_skill_slot_presenter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__updateRoleSkillSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/role_skill_slot_presenter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/role_skill_slot_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/role_skill_slot_presenter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/role_skill_slot_presenter.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._roleSkillTooltipId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/role_skill_slot_presenter.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.role_skill_slot_presenter.COMP7_LIGHT_TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter._roleSkillTooltipId (Runtime property descriptor)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter — INHERITS → comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleSkill (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleSkillLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__updateRoleSkillSlot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._getVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._roleSkillTooltipId (Runtime property descriptor)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:17Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 39 relationships.
