# comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter runtime API

- Module: comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:14Z
- Symbols: 99
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Comp7LightPlatoonPresenter", 
    "IComp7LightController", 
    "IPlatoonController", 
    "PlatoonPresenter", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager"
  ]
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7LightPlatoonPresenter__comp7LightController", 
    "_Comp7LightPlatoonPresenter__platoonController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "_onInventoryUpdate"
  ], 
  "bases": [
    "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
  ]
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/page/comp7_light_platoon_presenter.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/page/comp7_light_platoon_presenter.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/page/comp7_light_platoon_presenter.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter._onInventoryUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/page/comp7_light_platoon_presenter.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController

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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startAutoSearchOnUnitJoin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "mapID", 
      "entity", 
      "currentVehicle", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skipAmmocheck", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_PlatoonPresenter__appLoader", 
    "_PlatoonPresenter__getPlayerIndex", 
    "_PlatoonPresenter__getTooltip", 
    "_PlatoonPresenter__hangarGuiCtrl", 
    "_PlatoonPresenter__isNotAllowedQueueType", 
    "_PlatoonPresenter__onUpdatePrbControls", 
    "_PlatoonPresenter__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_initialize", 
    "_onInPlatoonAction", 
    "_onLoading", 
    "_onUpdatePlatoon", 
    "createPopOver", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPrbEntitySwitched", 
    "onUnitSizeChanged", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getPlayerIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getTooltip

- Kind: method
- Signature: (self, extendedSquadInfoVo, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extendedSquadInfoVo", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._PlatoonPresenter__isNotAllowedQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._PlatoonPresenter__onUpdatePrbControls

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._onInPlatoonAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._onUpdatePlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onArenaJoinFailure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onDequeued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onEnqueueError

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onEnqueued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onKickedFromArena

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onKickedFromQueue

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter._onInventoryUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.Comp7LightPlatoonPresenter — INHERITS → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.canStartSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.cancelSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.createPlatoon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.destroyUI (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getChannelController (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getFunctionalState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPermissions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPopoverParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPrbEntity (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getQueueType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getSquadManStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isInCoolDown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isInPlatoon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isInQueue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isInSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.leavePlatoon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.setPopoverParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.startSearch (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getPlayerIndex (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getTooltip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._PlatoonPresenter__isNotAllowedQueueType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._PlatoonPresenter__onUpdatePrbControls (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._getListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._onInPlatoonAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter._onUpdatePlatoon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.createPopOver (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onArenaJoinFailure (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onDequeued (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onEnqueueError (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onEnqueued (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onKickedFromArena (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onKickedFromQueue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onPrbEntitySwitched (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.onUnitSizeChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter.PlatoonPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- comp7_light.gui.impl.lobby.page.comp7_light_platoon_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:14Z | runtime_introspection | Read-only REPL inventory: 99 symbols and 101 relationships.
