# last_stand.gui.impl.lobby.platoon.platoon_search_view runtime API

- Module: last_stand.gui.impl.lobby.platoon.platoon_search_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:00:46Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.platoon.platoon_search_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ExtSearchingDropdownModel", 
    "IPlatoonController", 
    "LSSearchView", 
    "QUEUE_TYPE_TO_DIFFICULTY_LEVEL", 
    "R", 
    "SearchView", 
    "absolute_import", 
    "backport", 
    "dependency"
  ]
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel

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
    "gui.impl.gen.view_models.views.lobby.platoon.searching_dropdown_model.SearchingDropdownModel"
  ]
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_searching_dropdown_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel.getSelectedDifficulty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_searching_dropdown_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel.setSelectedDifficulty

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_searching_dropdown_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController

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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView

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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView._setBackgroundImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView", 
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

### last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView"
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "QUEUE_INFO_UPDATE_TIME", 
    "_SearchView__addListeners", 
    "_SearchView__askForPlayerQueueInfo", 
    "_SearchView__cancelSearch", 
    "_SearchView__initButtons", 
    "_SearchView__onOutsideClick", 
    "_SearchView__onQueueInfoReceived", 
    "_SearchView__platoonCtrl", 
    "_SearchView__removeListeners", 
    "_SearchView__updateEstimatedTime", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_layoutID", 
    "_onLoading", 
    "_setBackgroundImage", 
    "_viewModelClass", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "resetState", 
    "searchTimestamp", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_search_view.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__askForPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_search_view.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_search_view.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__initButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_search_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__onOutsideClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_search_view.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__onQueueInfoReceived

- Kind: method
- Signature: (self, queueInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_search_view.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_search_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__updateEstimatedTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_search_view.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_search_view.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_search_view.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._setBackgroundImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_search_view.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_search_view.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_search_view.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView.resetState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_search_view.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel.getSelectedDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel.setSelectedDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel — INHERITS → gui.impl.gen.view_models.views.lobby.platoon.searching_dropdown_model.SearchingDropdownModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.destroyUI (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getChannelController (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPermissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isInQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isInSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.startSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView._setBackgroundImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView._viewModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView — INHERITS → gui.impl.lobby.platoon.view.platoon_search_view.SearchView (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__addListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__askForPlayerQueueInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__cancelSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__initButtons (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__onOutsideClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__onQueueInfoReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__removeListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__updateEstimatedTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._setBackgroundImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView.getPrbEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView.resetState (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._viewModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_search_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.platoon.platoon_search_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:00:46Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 76 relationships.
