# grinch.gui.impl.battle.missile_hud_ctrl runtime API

- Module: grinch.gui.impl.battle.missile_hud_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:14Z
- Symbols: 106
- Resources: 0

## Runtime symbols

### grinch.gui.impl.battle.missile_hud_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "EQUIPMENT_STAGES", 
    "EventsHandler", 
    "GrinchAbilities", 
    "IBattleSessionProvider", 
    "Matrix", 
    "MissileHudCtrl", 
    "NULL_ENTITY_ID", 
    "TARGET_LOST_MARKER_DISABLE_ANIMATION_DELAY", 
    "TRACKING_COMPONENT_NAME", 
    "TargetingStatus", 
    "VEHICLE_VIEW_STATE", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "lostMarkerToggler", 
    "typing"
  ]
}

### grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer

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

### grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer", 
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

### grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer", 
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

### grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer", 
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

### grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer", 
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

### grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer", 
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

### grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer", 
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

### grinch.gui.impl.battle.missile_hud_ctrl.EQUIPMENT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### grinch.gui.impl.battle.missile_hud_ctrl.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.EQUIPMENT_STAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.GrinchAbilities

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "GRINCH_BLIZZARD", 
    "GRINCH_DART", 
    "GRINCH_HEAL", 
    "GRINCH_JUMP", 
    "GRINCH_MISSILES", 
    "GRINCH_RAGE", 
    "GRINCH_RAM", 
    "GRINCH_REPAIR_KIT", 
    "GRINCH_SONAR", 
    "GRINCH_STEALTH", 
    "GRINCH_TURRET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToAxis(self: Math.Matrix, arg0: int) -> Vector3\n\nThis method returns the axis represented by column n in the matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToOrigin(self: Math.Matrix) -> Vector3\n\nThis method returns the translation of the matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4\n\nThis method transforms the passed in Vector4 by the matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "get(self: Math.Matrix, arg0: int, arg1: int) -> float\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getElement(self: Math.Matrix, arg0: int, arg1: int) -> float\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invert(self: Math.Matrix) -> bool\n\nThis method sets the matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invertOrthonormal(self: Math.Matrix) -> None\n\nThis method sets the orthonormal matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None\n\nThis method sets the matrix to a look-at matrix, useful as a view matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to an orthogonal projection matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to a perspective projection matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the passed in matrix by the existing one.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the existing matrix by the passed in one.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method sets the matrix from a MatrixProvider.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIdentity(self: Math.Matrix) -> None\n\nThis method sets the matrix to the identity matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateX(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the X axis.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateY(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Y axis.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a rotation matrix given yaw, pitch and roll.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateZ(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Z axis.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setScale(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a scaling matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTranslate(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a translation matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setZero(self: Math.Matrix) -> None\n\nThis method sets the matrix to all zeroes.\n", 
    "kind": "native_callable"
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_disableLostMarker", 
    "_getEvents", 
    "_initEvents", 
    "_initMissileModel", 
    "_onEquipmentUpdated", 
    "_onTargetAcquired", 
    "_onTargetAcquiring", 
    "_onTargetLost", 
    "_onVehicleStateUpdated", 
    "_resetModels", 
    "_sessionProvider", 
    "dispose", 
    "viewModel"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._disableLostMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._initEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._initMissileModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onEquipmentUpdated

- Kind: method
- Signature: (self, stage, prevStage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stage", 
      "prevStage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onTargetAcquired

- Kind: method
- Signature: (self, targetVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onTargetAcquiring

- Kind: method
- Signature: (self, targetVehicleID, lockTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetVehicleID", 
      "lockTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onTargetLost

- Kind: method
- Signature: (self, targetVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._resetModels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl"
}

### grinch.gui.impl.battle.missile_hud_ctrl.NULL_ENTITY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch.gui.impl.battle.missile_hud_ctrl.TARGET_LOST_MARKER_DISABLE_ANIMATION_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### grinch.gui.impl.battle.missile_hud_ctrl.TRACKING_COMPONENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.impl.battle.missile_hud_ctrl.TargetingStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LOCKED", 
    "TARGETING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.battle.missile_hud_ctrl.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.missile_hud_ctrl._logger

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

### grinch.gui.impl.battle.missile_hud_ctrl.lostMarkerToggler

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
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

- grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.delayCallback (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.destroy (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.stopCallback (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- grinch.gui.impl.battle.missile_hud_ctrl.EQUIPMENT_STAGES — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._getCallbacks (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._getRestrictions (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._subscribe (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._unsubscribe (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.missile_hud_ctrl.GrinchAbilities — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyPoint (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyToAxis (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyToOrigin (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyV4Point (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyVector (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.get (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.getElement (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.invert (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.invertOrthonormal (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.lookAt (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.orthogonalProjection (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.perspectiveProjection (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.postMultiply (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.preMultiply (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.set (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setElement (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setIdentity (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setRotateX (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setRotateY (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setRotateYPR (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setRotateZ (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setScale (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setTranslate (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setZero (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_PROPERTY → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.determinant (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_PROPERTY → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.isMirrored (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_PROPERTY → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.pitch (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_PROPERTY → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.roll (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_PROPERTY → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.scale (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_PROPERTY → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.translation (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — DECLARES_PROPERTY → grinch.gui.impl.battle.missile_hud_ctrl.Matrix.yaw (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._disableLostMarker (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._initEvents (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._initMissileModel (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onEquipmentUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onTargetAcquired (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onTargetAcquiring (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onTargetLost (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._resetModels (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl — DECLARES_PROPERTY → grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl.viewModel (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.missile_hud_ctrl.TargetingStatus — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.missile_hud_ctrl.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.missile_hud_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.impl.battle.missile_hud_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.gui.impl.battle.missile_hud_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.battle.missile_hud_ctrl — IMPORTS → logging (Runtime module namespace reference)
- grinch.gui.impl.battle.missile_hud_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:14Z | runtime_introspection | Read-only REPL inventory: 106 symbols and 104 relationships.
