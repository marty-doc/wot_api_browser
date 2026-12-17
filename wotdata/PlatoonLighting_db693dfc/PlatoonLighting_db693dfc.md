# PlatoonLighting runtime API

- Module: PlatoonLighting
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:21Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### PlatoonLighting

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "ClientSelectableObject", 
    "EVENT_BUS_SCOPE", 
    "Enum", 
    "IPlatoonController", 
    "Math", 
    "PlatoonLighting", 
    "_PlatoonLightingStateMachineStates", 
    "_PlatoonLightingStateMachineTriggers", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "logging", 
    "makeCallbackWeak"
  ]
}

### PlatoonLighting.ClientSelectableObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_addEdgeDetect", 
    "_delEdgeDetect", 
    "_getCollisionModelsPrereqs", 
    "_getModelHeight", 
    "enabled", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onMouseDown", 
    "onMouseUp", 
    "prerequisites", 
    "setEnable", 
    "setHighlight"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "hangar_selectable_objects.interfaces.ISelectableObject"
  ]
}

### PlatoonLighting.ClientSelectableObject._addEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.ClientSelectableObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableObject.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.ClientSelectableObject._delEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.ClientSelectableObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableObject.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.ClientSelectableObject._getCollisionModelsPrereqs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.ClientSelectableObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableObject.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.ClientSelectableObject._getModelHeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.ClientSelectableObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableObject.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.ClientSelectableObject.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonLighting.ClientSelectableObject"
}

### PlatoonLighting.ClientSelectableObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.ClientSelectableObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableObject.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.ClientSelectableObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.ClientSelectableObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableObject.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.ClientSelectableObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.ClientSelectableObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableObject.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.ClientSelectableObject.onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.ClientSelectableObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableObject.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.ClientSelectableObject.onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.ClientSelectableObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableObject.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.ClientSelectableObject.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.ClientSelectableObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableObject.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.ClientSelectableObject.setEnable

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.ClientSelectableObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableObject.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.ClientSelectableObject.setHighlight

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.ClientSelectableObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "show"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableObject.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### PlatoonLighting.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### PlatoonLighting.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.IPlatoonController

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

### PlatoonLighting.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.IPlatoonController", 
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

### PlatoonLighting.PlatoonLighting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_PlatoonLighting__enablePlatoonLighting", 
    "_PlatoonLighting__enterPlatoon", 
    "_PlatoonLighting__leavePlatoon", 
    "_PlatoonLighting__onAnimatorLoaded", 
    "_PlatoonLighting__onPlatoonTankEnter", 
    "_PlatoonLighting__onPlatoonTankLeave", 
    "_PlatoonLighting__platoonController", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

### PlatoonLighting.PlatoonLighting._PlatoonLighting__enablePlatoonLighting

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.PlatoonLighting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonLighting.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.PlatoonLighting._PlatoonLighting__enterPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.PlatoonLighting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonLighting.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.PlatoonLighting._PlatoonLighting__leavePlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.PlatoonLighting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonLighting.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.PlatoonLighting._PlatoonLighting__onAnimatorLoaded

- Kind: method
- Signature: (self, resourceList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.PlatoonLighting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonLighting.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.PlatoonLighting._PlatoonLighting__onPlatoonTankEnter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.PlatoonLighting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonLighting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.PlatoonLighting._PlatoonLighting__onPlatoonTankLeave

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.PlatoonLighting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonLighting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.PlatoonLighting.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.PlatoonLighting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonLighting.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting.PlatoonLighting.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonLighting.PlatoonLighting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PlatoonLighting.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PlatoonLighting._PlatoonLightingStateMachineStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FULL_PLATOON", 
    "LEFT_TANK_READY", 
    "PLAYER_ORIGINAL_LIGHTING", 
    "PLAYER_PLATOON_LIGHTING", 
    "RIGHT_TANK_READY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### PlatoonLighting._PlatoonLightingStateMachineTriggers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "PLATOON_LEFT_ENTER", 
    "PLATOON_LEFT_EXIT", 
    "PLATOON_PLAYER_ENTER", 
    "PLATOON_PLAYER_EXIT", 
    "PLATOON_RIGHT_ENTER", 
    "PLATOON_RIGHT_EXIT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### PlatoonLighting._logger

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

### PlatoonLighting.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- PlatoonLighting.ClientSelectableObject — DECLARES_METHOD → PlatoonLighting.ClientSelectableObject._addEdgeDetect (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject — DECLARES_METHOD → PlatoonLighting.ClientSelectableObject._delEdgeDetect (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject — DECLARES_METHOD → PlatoonLighting.ClientSelectableObject._getCollisionModelsPrereqs (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject — DECLARES_METHOD → PlatoonLighting.ClientSelectableObject._getModelHeight (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject — DECLARES_METHOD → PlatoonLighting.ClientSelectableObject.onEnterWorld (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject — DECLARES_METHOD → PlatoonLighting.ClientSelectableObject.onLeaveWorld (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject — DECLARES_METHOD → PlatoonLighting.ClientSelectableObject.onMouseClick (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject — DECLARES_METHOD → PlatoonLighting.ClientSelectableObject.onMouseDown (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject — DECLARES_METHOD → PlatoonLighting.ClientSelectableObject.onMouseUp (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject — DECLARES_METHOD → PlatoonLighting.ClientSelectableObject.prerequisites (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject — DECLARES_METHOD → PlatoonLighting.ClientSelectableObject.setEnable (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject — DECLARES_METHOD → PlatoonLighting.ClientSelectableObject.setHighlight (Runtime class dictionary)
- PlatoonLighting.ClientSelectableObject — DECLARES_PROPERTY → PlatoonLighting.ClientSelectableObject.enabled (Runtime property descriptor)
- PlatoonLighting.ClientSelectableObject — INHERITS → BigWorld.Entity (Runtime class __bases__)
- PlatoonLighting.ClientSelectableObject — INHERITS → hangar_selectable_objects.interfaces.ISelectableObject (Runtime class __bases__)
- PlatoonLighting.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- PlatoonLighting.Enum — DECLARES_METHOD → PlatoonLighting.Enum._convert (Runtime class dictionary)
- PlatoonLighting.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.canStartSearch (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.cancelSearch (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.createPlatoon (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.destroyUI (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.getChannelController (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.getFunctionalState (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.getPermissions (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.getPopoverParams (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.getPrbEntity (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.getQueueType (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.getSquadManStates (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.isInCoolDown (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.isInPlatoon (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.isInQueue (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.isInSearch (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.leavePlatoon (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.setPopoverParams (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.startSearch (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — DECLARES_METHOD → PlatoonLighting.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- PlatoonLighting.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- PlatoonLighting.PlatoonLighting — DECLARES_METHOD → PlatoonLighting.PlatoonLighting._PlatoonLighting__enablePlatoonLighting (Runtime class dictionary)
- PlatoonLighting.PlatoonLighting — DECLARES_METHOD → PlatoonLighting.PlatoonLighting._PlatoonLighting__enterPlatoon (Runtime class dictionary)
- PlatoonLighting.PlatoonLighting — DECLARES_METHOD → PlatoonLighting.PlatoonLighting._PlatoonLighting__leavePlatoon (Runtime class dictionary)
- PlatoonLighting.PlatoonLighting — DECLARES_METHOD → PlatoonLighting.PlatoonLighting._PlatoonLighting__onAnimatorLoaded (Runtime class dictionary)
- PlatoonLighting.PlatoonLighting — DECLARES_METHOD → PlatoonLighting.PlatoonLighting._PlatoonLighting__onPlatoonTankEnter (Runtime class dictionary)
- PlatoonLighting.PlatoonLighting — DECLARES_METHOD → PlatoonLighting.PlatoonLighting._PlatoonLighting__onPlatoonTankLeave (Runtime class dictionary)
- PlatoonLighting.PlatoonLighting — DECLARES_METHOD → PlatoonLighting.PlatoonLighting.onEnterWorld (Runtime class dictionary)
- PlatoonLighting.PlatoonLighting — DECLARES_METHOD → PlatoonLighting.PlatoonLighting.onLeaveWorld (Runtime class dictionary)
- PlatoonLighting.PlatoonLighting — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- PlatoonLighting._PlatoonLightingStateMachineStates — INHERITS → enum.Enum (Runtime class __bases__)
- PlatoonLighting._PlatoonLightingStateMachineTriggers — INHERITS → enum.Enum (Runtime class __bases__)
- PlatoonLighting — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- PlatoonLighting — IMPORTS → AnimationSequence (Runtime module namespace reference)
- PlatoonLighting — IMPORTS → BigWorld (Runtime module namespace reference)
- PlatoonLighting — IMPORTS → Math (Runtime module namespace reference)
- PlatoonLighting — IMPORTS → gui.shared.events (Runtime module namespace reference)
- PlatoonLighting — IMPORTS → helpers.dependency (Runtime module namespace reference)
- PlatoonLighting — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:21Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 85 relationships.
