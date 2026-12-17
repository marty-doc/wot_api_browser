# last_stand.gui.battle_control.controllers.battle_gui_controller runtime API

- Module: last_stand.gui.battle_control.controllers.battle_gui_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:10Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_control.controllers.battle_gui_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Event", 
    "LSArenaPhasesComponent", 
    "LSBattleGUIController", 
    "LSBattleGUIControllerBase", 
    "LSBattleGoal", 
    "absolute_import", 
    "decimal_round", 
    "division", 
    "typing"
  ]
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent._onBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent._setupEnvironment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInstant"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.cleanBCMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.getInstance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.hideVehicleOnMinimap

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.isLastPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.set_activeEnvironment

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.set_activePhase

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.set_timeLeft

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "MAX_UI_CONVOY_PROGRESS", 
    "_BATTLE_GOALS_WITHOUT_TIMER", 
    "_getHintParams", 
    "_getRelevantGoal", 
    "_removeBattleCommunicationMarkers", 
    "getEnemiesInfo", 
    "updateConvoyDistanceIndicator", 
    "updateConvoyHealth", 
    "updateConvoyStatus", 
    "updateEnemiesInfo", 
    "updateEnemiesStatus", 
    "updateHealthBreakpoints"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
  ]
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController._getHintParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController._getRelevantGoal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController._removeBattleCommunicationMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.getEnemiesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateConvoyDistanceIndicator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateConvoyHealth

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateConvoyStatus

- Kind: method
- Signature: (self, convoyStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "convoyStatus"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateEnemiesInfo

- Kind: method
- Signature: (self, enemiesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enemiesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateEnemiesStatus

- Kind: method
- Signature: (self, enemiesStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enemiesStatus"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateHealthBreakpoints

- Kind: method
- Signature: (self, healthBreakpoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "healthBreakpoints"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_BATTLE_GOALS_WITHOUT_TIMER", 
    "_TIME_TO_END_NOTIFY", 
    "_UPDATE_PERIOD", 
    "_getAliveAllyVehicles", 
    "_getHintParams", 
    "_getRelevantGoal", 
    "_isPlayerVehicle", 
    "_onHideBattleHint", 
    "_onPhaseChanged", 
    "_onPhaseTimeChanged", 
    "_removeBattleCommunicationMarkers", 
    "_showRelevantBattleHint", 
    "_update", 
    "_updateBuff", 
    "addVehicleMarkerIcon", 
    "applyBuff", 
    "arenaPhases", 
    "battleHintsCtrl", 
    "currentGoal", 
    "getControllerID", 
    "guiSessionProvider", 
    "isVehicleHidden", 
    "isVehicleInvulnerable", 
    "onFactorsReady", 
    "removeVehicleMarkerIcon", 
    "setVehicleHidden", 
    "setVehicleInvulnerable", 
    "startControl", 
    "stopControl", 
    "unApplyBuff", 
    "vehicleMarkerIcons"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._getAliveAllyVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._getHintParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._getRelevantGoal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._isPlayerVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._onHideBattleHint

- Kind: method
- Signature: (self, battleHint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleHint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._onPhaseChanged

- Kind: method
- Signature: (self, arenaPhases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaPhases"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._onPhaseTimeChanged

- Kind: method
- Signature: (self, timeLeft, prev, lastPhase, isTimerAlarmEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "prev", 
      "lastPhase", 
      "isTimerAlarmEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._removeBattleCommunicationMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._showRelevantBattleHint

- Kind: method
- Signature: (self, prevGoal, newGoal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevGoal", 
      "newGoal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._updateBuff

- Kind: method
- Signature: (self, isActive, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isActive", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.addVehicleMarkerIcon

- Kind: method
- Signature: (self, vehicleID, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "iconName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.applyBuff

- Kind: method
- Signature: (self, data, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.arenaPhases

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.battleHintsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.currentGoal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.isVehicleHidden

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.isVehicleInvulnerable

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.onFactorsReady

- Kind: method
- Signature: (self, vehicleID, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.removeVehicleMarkerIcon

- Kind: method
- Signature: (self, vehicleID, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "iconName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.setVehicleHidden

- Kind: method
- Signature: (self, vehicleID, isHidden)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isHidden"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.setVehicleInvulnerable

- Kind: method
- Signature: (self, vehicleID, isInvulnerable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isInvulnerable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.unApplyBuff

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller_base.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.vehicleMarkerIcons

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGoal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CONVOY_DESTROYED_ENEMIES_LEFT", 
    "DESTROY_ENEMIES", 
    "LAST_WAVE_FINISHED", 
    "STOP_CONVOY", 
    "UNKNOWN", 
    "WAVE_FINISHED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.battle_control.controllers.battle_gui_controller.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "number", 
      "precision", 
      "rounding"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "ROUND_HALF_UP"
    ], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 65, 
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

- last_stand.gui.battle_control.controllers.battle_gui_controller.Event — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.Event.clear (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._getAliveAllyVehicles (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._getHintParams (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._getRelevantGoal (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._isPlayerVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._onHideBattleHint (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._onPhaseChanged (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._onPhaseTimeChanged (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._removeBattleCommunicationMarkers (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._showRelevantBattleHint (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._update (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._updateBuff (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.addVehicleMarkerIcon (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.applyBuff (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.getControllerID (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.isVehicleHidden (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.isVehicleInvulnerable (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.onFactorsReady (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.removeVehicleMarkerIcon (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.setVehicleHidden (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.setVehicleInvulnerable (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.startControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.stopControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.unApplyBuff (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.arenaPhases (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.battleHintsCtrl (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.currentGoal (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.vehicleMarkerIcons (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController._getHintParams (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController._getRelevantGoal (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController._removeBattleCommunicationMarkers (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.getEnemiesInfo (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateConvoyDistanceIndicator (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateConvoyHealth (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateConvoyStatus (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateEnemiesInfo (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateEnemiesStatus (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateHealthBreakpoints (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController — INHERITS → last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGoal — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:10Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 56 relationships.
