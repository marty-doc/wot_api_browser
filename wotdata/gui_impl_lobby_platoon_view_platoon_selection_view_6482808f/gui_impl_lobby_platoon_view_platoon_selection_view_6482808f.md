# gui.impl.lobby.platoon.view.platoon_selection_view runtime API

- Module: gui.impl.lobby.platoon.view.platoon_selection_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:00Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### gui.impl.lobby.platoon.view.platoon_selection_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "IPlatoonController", 
    "PlatoonDropdownEvent", 
    "PopOverWindowModel", 
    "PreloadableWindow", 
    "R", 
    "SelectionWindow", 
    "ViewFlags", 
    "WelcomeView", 
    "WindowFlags", 
    "WindowLayer", 
    "WindowView", 
    "_logger", 
    "dependency", 
    "g_eventBus", 
    "logging", 
    "strButtons"
  ]
}

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController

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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.PlatoonDropdownEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "NAME"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getBoundHeight", 
    "getBoundWidth", 
    "getBoundX", 
    "getBoundY", 
    "getDirectionType", 
    "getIsCloseBtnVisible", 
    "setBoundHeight", 
    "setBoundWidth", 
    "setBoundX", 
    "setBoundY", 
    "setDirectionType", 
    "setIsCloseBtnVisible"
  ], 
  "bases": [
    "gui.impl.gen.view_models.windows.window_model.WindowModel"
  ]
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/pop_over_window_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getBoundHeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/pop_over_window_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getBoundWidth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/pop_over_window_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getBoundX

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/pop_over_window_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getBoundY

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/pop_over_window_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getDirectionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/pop_over_window_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getIsCloseBtnVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/pop_over_window_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setBoundHeight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/pop_over_window_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setBoundWidth

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/pop_over_window_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setBoundX

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/pop_over_window_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setBoundY

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/pop_over_window_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setDirectionType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/pop_over_window_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setIsCloseBtnVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/pop_over_window_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isPreloading", 
    "_onContentReady", 
    "preload"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow._isPreloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/platoon_helpers.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow._onContentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/platoon_helpers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow.preload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/platoon_helpers.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SelectionWindow__platoonCtrl", 
    "_finalize", 
    "_onContentReady", 
    "hide", 
    "popOverModel", 
    "preBattleView", 
    "show"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow"
  ]
}

### gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_selection_view.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow._onContentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_selection_view.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "destroy"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_selection_view.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow.popOverModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow.preBattleView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focus"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_selection_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.platoon.view.platoon_selection_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView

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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__onCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__showSettingsCallback

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__updateFindButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._initButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._onFind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._onOutsideClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._setBattleTypeRelatedProps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.hideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView", 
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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.platoon.view.platoon_selection_view.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.platoon.view.platoon_selection_view.WindowView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.lobby.platoon.view.platoon_selection_view.WindowView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WindowView"
}

### gui.impl.lobby.platoon.view.platoon_selection_view._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view.PlatoonDropdownEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getBoundHeight (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getBoundWidth (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getBoundX (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getBoundY (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getDirectionType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getIsCloseBtnVisible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setBoundHeight (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setBoundWidth (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setBoundX (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setBoundY (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setDirectionType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setIsCloseBtnVisible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel — INHERITS → gui.impl.gen.view_models.windows.window_model.WindowModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow._isPreloading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow._onContentReady (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow.preload (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow._onContentReady (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow.hide (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow.show (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow.popOverModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow.preBattleView (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow — INHERITS → gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__onCreate (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__showSettingsCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__updateFindButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._initButtons (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._onFind (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._onOutsideClick (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.hideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._viewModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view.WindowView — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_selection_view.WindowView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_selection_view.WindowView — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.platoon.view.platoon_selection_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_selection_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:00Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 104 relationships.
