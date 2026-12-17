# comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items runtime API

- Module: comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:30Z
- Symbols: 68
- Resources: 0

## Runtime symbols

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "IComp7LightController", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PrimeTimeStatus", 
    "QUEUE_TYPE", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "SelectorItem", 
    "SpecialSquadItem", 
    "_Comp7LightItem", 
    "_Comp7LightSquadItem", 
    "absolute_import", 
    "addComp7LightBattleType", 
    "addComp7LightSquadType", 
    "backport", 
    "comp7_light_prb_helpers", 
    "dependency", 
    "selectorUtils"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController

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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_data", 
    "_doSelect", 
    "_isDisabled", 
    "_isExtra", 
    "_isKnownBattleType", 
    "_isLocked", 
    "_isNew", 
    "_isSelected", 
    "_isVisible", 
    "_label", 
    "_order", 
    "_selectorType", 
    "_update", 
    "getData", 
    "getFightButtonHighlight", 
    "getFightButtonLabel", 
    "getFormattedLabel", 
    "getHighlightLinkage", 
    "getLabel", 
    "getLargerIcon", 
    "getOrder", 
    "getSelectorType", 
    "getSmallIcon", 
    "getSpecialBGIcon", 
    "getVO", 
    "hasSparksAnimation", 
    "isDemoButtonDisabled", 
    "isDisabled", 
    "isExtra", 
    "isLocked", 
    "isRandomBattle", 
    "isSelected", 
    "isSelectorBtnEnabled", 
    "isShowEventIndication", 
    "isShowNewIndicator", 
    "isVisible", 
    "lobbyContext", 
    "select", 
    "setLocked", 
    "update"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._doSelect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._isKnownBattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFightButtonHighlight

- Kind: method
- Signature: (self, isNewbie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isNewbie"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFightButtonLabel

- Kind: method
- Signature: (self, state, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "playerInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFormattedLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getHighlightLinkage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isNewbie", 
      "defaultLinkage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getLargerIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSelectorType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSpecialBGIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.hasSparksAnimation

- Kind: method
- Signature: (self, isNewbie, hasEventIndication)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isNewbie", 
      "hasEventIndication"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isDemoButtonDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isSelectorBtnEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isShowEventIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isShowNewIndicator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.select

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.setLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_update", 
    "getVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7LightItem__comp7LightController", 
    "_update", 
    "isRandomBattle", 
    "select"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightItem.isRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightItem.select

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightSquadItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Comp7LightSquadItem__comp7LightController", 
    "_update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightSquadItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightSquadItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.addComp7LightBattleType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "items"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.addComp7LightSquadType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "items"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 27, 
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

- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_TYPE — INHERITS → constants.PREBATTLE_TYPE (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._doSelect (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._isKnownBattleType (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._update (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFightButtonHighlight (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFightButtonLabel (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFormattedLabel (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getHighlightLinkage (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getLabel (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getLargerIcon (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getOrder (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSelectorType (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSmallIcon (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSpecialBGIcon (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getVO (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.hasSparksAnimation (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isDemoButtonDisabled (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isDisabled (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isExtra (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isLocked (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isRandomBattle (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isSelected (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isSelectorBtnEnabled (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isShowEventIndication (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isShowNewIndicator (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isVisible (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.select (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.setLocked (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.update (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem._update (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem.getVO (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightItem._update (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightItem.isRandomBattle (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightItem.select (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightSquadItem — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightSquadItem._update (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items._Comp7LightSquadItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → comp7_light.gui.prb_control.entities.comp7_light_prb_helpers (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:30Z | runtime_introspection | Read-only REPL inventory: 68 symbols and 72 relationships.
