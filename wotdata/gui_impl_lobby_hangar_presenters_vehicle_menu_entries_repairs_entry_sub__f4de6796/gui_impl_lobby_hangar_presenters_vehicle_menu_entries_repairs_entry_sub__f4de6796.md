# gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter runtime API

- Module: gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:34Z
- Symbols: 95
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseMenuEntrySubPresenter", 
    "EVENT_BUS_SCOPE", 
    "IPlatoonController", 
    "IPrbListener", 
    "NeedRepair", 
    "NeedRepairMainContent", 
    "RepairsEntrySubPresenter", 
    "VehicleMenuModel", 
    "VehicleRepairAction", 
    "absolute_import", 
    "adisp", 
    "dependency", 
    "events", 
    "g_currentVehicle"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BaseMenuEntrySubPresenter__hangarSpace", 
    "_cameraController", 
    "_getMenuEntryState", 
    "_getState", 
    "onNavigate", 
    "packEntry"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/base_menu_entry_sub_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/base_menu_entry_sub_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/base_menu_entry_sub_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/base_menu_entry_sub_presenter.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.EVENT_BUS_SCOPE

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_NeedRepair__calculateRepairPercentage", 
    "_NeedRepair__getPrice", 
    "_NeedRepair__repairClazz", 
    "_NeedRepair__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buyContent", 
    "_exchangeComplete", 
    "_finalize", 
    "_initialize", 
    "_mainContent", 
    "_onAccept", 
    "_onCancel", 
    "_onInventoryResync", 
    "_onLoading", 
    "_stateToContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._NeedRepair__calculateRepairPercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._NeedRepair__getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._exchangeComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._onAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._stateToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepairMainContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepairMainContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepairMainContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/main_content/main_contents.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepairMainContent.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepairMainContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "repairPercentage"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/main_content/main_contents.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_RepairsEntrySubPresenter__handleRepair", 
    "_RepairsEntrySubPresenter__onCameraEnabledChange", 
    "_RepairsEntrySubPresenter__onPlatoonMembersUpdate", 
    "_RepairsEntrySubPresenter__onPrbEntitySwitched", 
    "_RepairsEntrySubPresenter__platoonCtrl", 
    "_getEvents", 
    "_getListeners", 
    "_getState", 
    "onNavigate"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter._RepairsEntrySubPresenter__handleRepair

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter._RepairsEntrySubPresenter__onCameraEnabledChange

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/repairs_entry_sub_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter._RepairsEntrySubPresenter__onPlatoonMembersUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/repairs_entry_sub_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter._RepairsEntrySubPresenter__onPrbEntitySwitched

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/repairs_entry_sub_presenter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/repairs_entry_sub_presenter.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/repairs_entry_sub_presenter.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/repairs_entry_sub_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter.onNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/repairs_entry_sub_presenter.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BATTLE_NEEDED", 
    "CREW_MEMBERS_RETIRED", 
    "CRITICAL", 
    "DISABLED", 
    "ENABLED", 
    "PRO_BOOST_TOOLTIP_ACTIVE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_MODE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_VEHICLE", 
    "PRO_BOOST_TOOLTIP_LOCKED", 
    "PRO_BOOST_TOOLTIP_LOCKED_ACTIVE", 
    "UNAVAILABLE", 
    "WARNING", 
    "_initialize", 
    "getMenuEntries", 
    "getMenuEntriesType", 
    "onNavigate", 
    "setMenuEntries"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel.getMenuEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel.setMenuEntries

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleRepairAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleRepairAction._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleRepairAction", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleRepairAction._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleRepairAction", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.BaseMenuEntrySubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepairMainContent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepairMainContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepairMainContent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepairMainContent.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepairMainContent — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._NeedRepair__calculateRepairPercentage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._NeedRepair__getPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._exchangeComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._onAccept (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._onCancel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair._stateToContent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.NeedRepair — INHERITS → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter._RepairsEntrySubPresenter__handleRepair (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter._RepairsEntrySubPresenter__onCameraEnabledChange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter._RepairsEntrySubPresenter__onPlatoonMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter._RepairsEntrySubPresenter__onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.RepairsEntrySubPresenter — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel.getMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel.setMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleMenuModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleRepairAction — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleRepairAction._action (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleRepairAction — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleRepairAction._confirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter.VehicleRepairAction — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter — IMPORTS → adisp (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:34Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 98 relationships.
