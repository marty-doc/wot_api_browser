# comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view runtime API

- Module: comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:19Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COMP7_LIGHT_SEASON_MODIFIERS_DOMAIN", 
    "Comp7LightModifiersDataProvider", 
    "Comp7LightModifiersDomainTooltipView", 
    "GameplayImpact", 
    "IComp7LightController", 
    "ModifiersDataProvider", 
    "ModifiersDomainTooltipView", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.COMP7_LIGHT_SEASON_MODIFIERS_DOMAIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_readClientDomain", 
    "isHiddenModifier"
  ], 
  "bases": [
    "battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider._readClientDomain

- Kind: method
- Signature: (self, modifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modifier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/comp7_light_modifiers_domain_tooltip_view.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider.isHiddenModifier

- Kind: method
- Signature: (cls, mod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mod"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/comp7_light_modifiers_domain_tooltip_view.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDomainTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7LightModifiersDomainTooltipView__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDomainTooltipView.getModifiersDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDomainTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/comp7_light_modifiers_domain_tooltip_view.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.GameplayImpact

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "HIDDEN", 
    "ID_TO_NAME", 
    "NAMES", 
    "NAME_TO_ID", 
    "NEGATIVE", 
    "POSITIVE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController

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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ModifiersDataProvider__domains", 
    "_ModifiersDataProvider__modifiers", 
    "_ModifiersDataProvider__modifiersByDomain", 
    "_readClientDomain", 
    "getDomainModifiers", 
    "getDomains", 
    "getModifiers", 
    "isHiddenModifier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider._readClientDomain

- Kind: method
- Signature: (self, modifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modifier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/feature/modifiers_data_provider.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider.getDomainModifiers

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "domain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/feature/modifiers_data_provider.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider.getDomains

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/feature/modifiers_data_provider.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider.getModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/feature/modifiers_data_provider.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider.isHiddenModifier

- Kind: method
- Signature: (cls, mod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mod"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/feature/modifiers_data_provider.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ModifiersDomainTooltipView__invalidateModifiers", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_invalidateSubModes", 
    "_modifiersDomain", 
    "_onLoading", 
    "getModifiersDataProvider", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView._ModifiersDomainTooltipView__invalidateModifiers

- Kind: method
- Signature: (self, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modifiers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/tooltips/modifiers_domain_tooltip_view.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/tooltips/modifiers_domain_tooltip_view.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView._invalidateSubModes

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/tooltips/modifiers_domain_tooltip_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/tooltips/modifiers_domain_tooltip_view.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView.getModifiersDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/tooltips/modifiers_domain_tooltip_view.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider._readClientDomain (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider.isHiddenModifier (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDataProvider — INHERITS → battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDomainTooltipView — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDomainTooltipView.getModifiersDataProvider (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.Comp7LightModifiersDomainTooltipView — INHERITS → battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.GameplayImpact — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider._readClientDomain (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider.getDomainModifiers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider.getDomains (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider.getModifiers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider.isHiddenModifier (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView._ModifiersDomainTooltipView__invalidateModifiers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView._invalidateSubModes (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView.getModifiersDataProvider (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view.ModifiersDomainTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.comp7_light_modifiers_domain_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:19Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 42 relationships.
