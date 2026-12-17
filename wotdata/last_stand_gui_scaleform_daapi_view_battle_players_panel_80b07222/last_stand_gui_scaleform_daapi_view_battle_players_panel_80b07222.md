# last_stand.gui.scaleform.daapi.view.battle.players_panel runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.players_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:59Z
- Symbols: 85
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.players_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "CallbackDelayer", 
    "ICONS_SIZES", 
    "LSArenaPhasesComponent", 
    "LSPlayersPanel", 
    "LSPlayersPanelMeta", 
    "LSTeamInfoStatsComponent", 
    "LSVoipHelper", 
    "absolute_import", 
    "avatar_getter", 
    "buildBadge", 
    "g_playerEvents"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.ICONS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "X110", 
    "X220", 
    "X232", 
    "X24", 
    "X32", 
    "X320", 
    "X48", 
    "X550", 
    "X80"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent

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

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent", 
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

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent._onBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent", 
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

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent._setupEnvironment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent", 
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

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.cleanBCMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent", 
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

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.getInstance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent", 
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

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.hideVehicleOnMinimap

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent", 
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

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.isLastPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent", 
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

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent", 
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

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.set_activeEnvironment

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent", 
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

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.set_activePhase

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent", 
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

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent", 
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

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.set_timeLeft

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent", 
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

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_LSPlayersPanel__getVehicleMaxHealth", 
    "_LSPlayersPanel__onAvatarReady", 
    "_LSPlayersPanel__onPostMortemSwitched", 
    "_LSPlayersPanel__onRespawnBaseMoving", 
    "_LSPlayersPanel__setVehicleHealth", 
    "_LSPlayersPanel__updateAllTeamates", 
    "_LSPlayersPanel__updateTeamPanel", 
    "_LSPlayersPanel__updateTeamPanelImpl", 
    "_LSPlayersPanel__updateTeammate", 
    "_UPDATE_PERIOD", 
    "_dispose", 
    "_populate", 
    "arenaPhases", 
    "onTalkDown", 
    "onTalkUp", 
    "onVoiceChatClick", 
    "teamInfoStats"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__getVehicleMaxHealth

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/players_panel.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/players_panel.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/players_panel.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/players_panel.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__setVehicleHealth

- Kind: method
- Signature: (self, vInfo, health, forceUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vInfo", 
      "health", 
      "forceUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/players_panel.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__updateAllTeamates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/players_panel.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__updateTeamPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/players_panel.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__updateTeamPanelImpl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/players_panel.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__updateTeammate

- Kind: method
- Signature: (self, vInfo, hpCurrent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vInfo", 
      "hpCurrent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/players_panel.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/players_panel.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/players_panel.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.arenaPhases

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.onTalkDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/players_panel.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.onTalkUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/players_panel.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.onVoiceChatClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/players_panel.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.teamInfoStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "as_setIsTalkS", 
    "as_setPlayerDeadS", 
    "as_setPlayerPanelHpS", 
    "as_setPlayerPanelInfoS", 
    "as_setPostmortemS", 
    "as_setVoiceChatActivatedS", 
    "as_setVoiceChatAvailableS", 
    "as_setVoiceChatBindingsS", 
    "as_setVoiceChatEnabledS", 
    "onTalkDown", 
    "onTalkUp", 
    "onVoiceChatClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setIsTalkS

- Kind: method
- Signature: (self, isTalk)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTalk"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSPlayersPanelMeta.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setPlayerDeadS

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSPlayersPanelMeta.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setPlayerPanelHpS

- Kind: method
- Signature: (self, vehID, hpMax, hpCurrent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehID", 
      "hpMax", 
      "hpCurrent"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSPlayersPanelMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setPlayerPanelInfoS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSPlayersPanelMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setPostmortemS

- Kind: method
- Signature: (self, isPostmortem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPostmortem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSPlayersPanelMeta.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setVoiceChatActivatedS

- Kind: method
- Signature: (self, isActivated)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActivated"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSPlayersPanelMeta.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setVoiceChatAvailableS

- Kind: method
- Signature: (self, isAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAvailable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSPlayersPanelMeta.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setVoiceChatBindingsS

- Kind: method
- Signature: (self, chatBind, talkBind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chatBind", 
      "talkBind"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSPlayersPanelMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setVoiceChatEnabledS

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSPlayersPanelMeta.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.onTalkDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSPlayersPanelMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.onTalkUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSPlayersPanelMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.onVoiceChatClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSPlayersPanelMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_getValue", 
    "getAssist", 
    "getBlocked", 
    "getDamage", 
    "getInstance", 
    "getTeamHealth", 
    "getTeamSouls", 
    "onDestroy", 
    "set_assist", 
    "set_blocked", 
    "set_damage", 
    "set_teamHealth"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "data", 
      "vehicleID", 
      "default"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "0"
    ], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getAssist

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getBlocked

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getDamage

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getInstance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getTeamHealth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getTeamSouls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.set_assist

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.set_blocked

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.set_damage

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.set_teamHealth

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_LSVoipHelper__component", 
    "_LSVoipHelper__getKeyBind", 
    "_LSVoipHelper__handleKeyDown", 
    "_LSVoipHelper__handleKeyUp", 
    "_LSVoipHelper__handleVoipStatusKeyEvent", 
    "_LSVoipHelper__isAvailable", 
    "_LSVoipHelper__sessionProvider", 
    "_LSVoipHelper__settingsCore", 
    "_LSVoipHelper__subscribe", 
    "_LSVoipHelper__unsubscribe", 
    "_LSVoipHelper__update", 
    "_onSettingsChanged", 
    "_playsound", 
    "_updateMapping", 
    "_voipController", 
    "dispose", 
    "isEnabled", 
    "isJoined", 
    "populate", 
    "toggleChannelConnection", 
    "toggleMute"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__getKeyBind

- Kind: method
- Signature: (cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__handleKeyDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__handleKeyUp

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__handleVoipStatusKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__update

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._playsound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._updateMapping

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._voipController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.isJoined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.toggleChannelConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.toggleMute

- Kind: method
- Signature: (self, isMuted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMuted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.buildBadge

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "badgeID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/badges.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.delayCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.stopCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.ICONS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setIsTalkS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setPlayerDeadS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setPlayerPanelHpS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setPlayerPanelInfoS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setPostmortemS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setVoiceChatActivatedS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setVoiceChatAvailableS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setVoiceChatBindingsS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setVoiceChatEnabledS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.onTalkDown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.onTalkUp (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.onVoiceChatClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta — INHERITS → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__getVehicleMaxHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__onAvatarReady (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__onRespawnBaseMoving (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__setVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__updateAllTeamates (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__updateTeamPanel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__updateTeamPanelImpl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__updateTeammate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.onTalkDown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.onTalkUp (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.onVoiceChatClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.arenaPhases (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.teamInfoStats (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel — INHERITS → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent._getValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getAssist (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getBlocked (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getDamage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getInstance (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getTeamHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getTeamSouls (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.set_assist (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.set_blocked (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.set_damage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.set_teamHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__getKeyBind (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__handleKeyDown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__handleKeyUp (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__handleVoipStatusKeyEvent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__subscribe (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__unsubscribe (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._playsound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._updateMapping (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.toggleChannelConnection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.toggleMute (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._voipController (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.isEnabled (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.isJoined (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.players_panel — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- last_stand.gui.scaleform.daapi.view.battle.players_panel — IMPORTS → BattleReplay (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.players_panel — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.players_panel — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:59Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 86 relationships.
