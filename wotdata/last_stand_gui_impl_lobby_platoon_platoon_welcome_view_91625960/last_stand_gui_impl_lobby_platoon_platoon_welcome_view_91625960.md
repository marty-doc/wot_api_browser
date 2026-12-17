# last_stand.gui.impl.lobby.platoon.platoon_welcome_view runtime API

- Module: last_stand.gui.impl.lobby.platoon.platoon_welcome_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:00:47Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ExtPlatoonDropdownModel", 
    "IPlatoonController", 
    "LSSearchView", 
    "LSWelcomeView", 
    "QUEUE_TYPE_TO_DIFFICULTY_LEVEL", 
    "R", 
    "WelcomeView", 
    "absolute_import", 
    "backport", 
    "dependency"
  ]
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getSelectedDifficulty", 
    "setSelectedDifficulty"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.platoon.platoon_dropdown_model.PlatoonDropdownModel"
  ]
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_platoon_dropdown_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel.getSelectedDifficulty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_platoon_dropdown_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel.setSelectedDifficulty

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_platoon_dropdown_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController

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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LSSearchView__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_layoutID", 
    "_setBackgroundImage", 
    "_viewModelClass"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
  ]
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView._setBackgroundImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon/platoon_search_view.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView"
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LSWelcomeView__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_layoutID", 
    "_onFind", 
    "_setBattleTypeRelatedProps", 
    "_viewModelClass"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
  ]
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView._onFind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon/platoon_welcome_view.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView._setBattleTypeRelatedProps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon/platoon_welcome_view.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView"
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_WelcomeView__lobbyContext", 
    "_WelcomeView__onAvailableTiersForSearchChanged", 
    "_WelcomeView__onCreate", 
    "_WelcomeView__onServerSettingsChange", 
    "_WelcomeView__platoonCtrl", 
    "_WelcomeView__showSettingsCallback", 
    "_WelcomeView__updateFindButton", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initButtons", 
    "_layoutID", 
    "_onFind", 
    "_onLoading", 
    "_onOutsideClick", 
    "_removeListeners", 
    "_setBattleTypeRelatedProps", 
    "_viewModelClass", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "hideSettings", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__onCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__showSettingsCallback

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__updateFindButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._initButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._onFind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._onOutsideClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._setBattleTypeRelatedProps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.hideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updateTiersLimitSubview"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel.getSelectedDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel.setSelectedDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel — INHERITS → gui.impl.gen.view_models.views.lobby.platoon.platoon_dropdown_model.PlatoonDropdownModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.destroyUI (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getChannelController (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPermissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isInQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isInSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.startSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView._setBackgroundImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView._viewModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView — INHERITS → gui.impl.lobby.platoon.view.platoon_search_view.SearchView (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView._onFind (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView._viewModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView — INHERITS → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__onCreate (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__onServerSettingsChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__showSettingsCallback (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__updateFindButton (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._addListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._initButtons (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._onFind (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._onOutsideClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._removeListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.getPrbEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.hideSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._viewModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:00:47Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 82 relationships.
