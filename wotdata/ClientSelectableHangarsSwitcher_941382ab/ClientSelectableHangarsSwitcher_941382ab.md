# ClientSelectableHangarsSwitcher runtime API

- Module: ClientSelectableHangarsSwitcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:51Z
- Symbols: 98
- Resources: 0

## Runtime symbols

### ClientSelectableHangarsSwitcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_ROYALE_SCENE", 
    "BigWorld", 
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "ClientSelectableHangarsSwitcher", 
    "ClientSelectableObject", 
    "FESTIVAL_SCENE", 
    "IBattleRoyaleController", 
    "IHangarSpace", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_eventBus", 
    "logging"
  ]
}

### ClientSelectableHangarsSwitcher.BATTLE_ROYALE_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ClientSelectableHangarsSwitcher.CameraMovementStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientSelectableHangarsSwitcher.CameraRelatedEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ClientSelectableHangarsSwitcher__clear", 
    "_ClientSelectableHangarsSwitcher__isHangarVehicleEntity", 
    "_ClientSelectableHangarsSwitcher__onCameraEntityUpdated", 
    "_ClientSelectableHangarsSwitcher__selectRandomBattle", 
    "_ClientSelectableHangarsSwitcher__selectRoyaleBattle", 
    "battleRoyale", 
    "hangarSpace", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableHangarsSwitcher.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__isHangarVehicleEntity

- Kind: method
- Signature: (self, entityId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableHangarsSwitcher.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__onCameraEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableHangarsSwitcher.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableHangarsSwitcher.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableHangarsSwitcher.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableHangarsSwitcher.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableHangarsSwitcher.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableHangarsSwitcher.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.ClientSelectableObject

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

### ClientSelectableHangarsSwitcher.ClientSelectableObject._addEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject", 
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

### ClientSelectableHangarsSwitcher.ClientSelectableObject._delEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject", 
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

### ClientSelectableHangarsSwitcher.ClientSelectableObject._getCollisionModelsPrereqs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject", 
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

### ClientSelectableHangarsSwitcher.ClientSelectableObject._getModelHeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject", 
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

### ClientSelectableHangarsSwitcher.ClientSelectableObject.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

### ClientSelectableHangarsSwitcher.ClientSelectableObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject", 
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

### ClientSelectableHangarsSwitcher.ClientSelectableObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject", 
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

### ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject", 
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

### ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject", 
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

### ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject", 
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

### ClientSelectableHangarsSwitcher.ClientSelectableObject.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject", 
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

### ClientSelectableHangarsSwitcher.ClientSelectableObject.setEnable

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject", 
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

### ClientSelectableHangarsSwitcher.ClientSelectableObject.setHighlight

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject", 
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

### ClientSelectableHangarsSwitcher.FESTIVAL_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "place"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isModeSelector"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSubModeID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "updateNeeded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "parent", 
      "guiLoader"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientSelectableHangarsSwitcher.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableHangarsSwitcher.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ClientSelectableHangarsSwitcher.CameraMovementStates — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__clear (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__isHangarVehicleEntity (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__onCameraEntityUpdated (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__selectRandomBattle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__selectRoyaleBattle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onEnterWorld (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onLeaveWorld (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onMouseClick (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject._addEdgeDetect (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject._delEdgeDetect (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject._getCollisionModelsPrereqs (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject._getModelHeight (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject.onEnterWorld (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject.onLeaveWorld (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseClick (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseDown (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseUp (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject.prerequisites (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject.setEnable (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject.setHighlight (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.ClientSelectableObject.enabled (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — INHERITS → BigWorld.Entity (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — INHERITS → hangar_selectable_objects.interfaces.ISelectableObject (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.fightClick (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getModeState (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getQuests (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStats (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isActive (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.destroy (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.getAnchorParams (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.init (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.refreshSpace (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.removeVehicle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.spaceLoading (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.inited (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.isModelLoaded (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.isPremium (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.space (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.spaceID (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.spaceInited (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.spacePath (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.videoCameraController (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.visibilityMask (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientSelectableHangarsSwitcher — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- ClientSelectableHangarsSwitcher — IMPORTS → BigWorld (Runtime module namespace reference)
- ClientSelectableHangarsSwitcher — IMPORTS → helpers.dependency (Runtime module namespace reference)
- ClientSelectableHangarsSwitcher — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:51Z | runtime_introspection | Read-only REPL inventory: 98 symbols and 100 relationships.
