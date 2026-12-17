# story_mode.gui.shared.event_dispatcher runtime API

- Module: story_mode.gui.shared.event_dispatcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:22Z
- Symbols: 144
- Resources: 0

## Runtime symbols

### story_mode.gui.shared.event_dispatcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "IArenaLoadController", 
    "IBattleSessionProvider", 
    "IGuiLoader", 
    "INotificationWindowController", 
    "IStoryModeController", 
    "LOGGER_NAME", 
    "MissionId", 
    "R", 
    "SFViewLoadParams", 
    "UseStoryModeFading", 
    "VIEW_ALIAS", 
    "WindowNotificationCommand", 
    "_ArenaLoadedChecker", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getIntroVideoSettings", 
    "getLogger", 
    "ifNotArenaLoaded", 
    "isViewLoaded", 
    "sendViewLoadedEvent", 
    "showBattleResultWindow", 
    "showCongratulationsWindow", 
    "showEpilogueWindow", 
    "showEventWelcomeWindow", 
    "showIntro", 
    "showIntroVideo", 
    "showNewbieAdvertisingWindow", 
    "showOnboardingBattleResultWindow", 
    "showOutroVideo", 
    "showPrebattleAndGoToQueue", 
    "showPrebattleWindow", 
    "showQueueWindow", 
    "typing", 
    "wraps"
  ]
}

### story_mode.gui.shared.event_dispatcher.EVENT_BUS_SCOPE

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

### story_mode.gui.shared.event_dispatcher.IArenaLoadController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "getCtrlScope", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

### story_mode.gui.shared.event_dispatcher.IArenaLoadController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IArenaLoadController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IArenaLoadController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IArenaLoadController.spaceLoadStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IArenaLoadController.updateSpaceLoadProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IArenaLoadController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider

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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider", 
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

### story_mode.gui.shared.event_dispatcher.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

### story_mode.gui.shared.event_dispatcher.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

### story_mode.gui.shared.event_dispatcher.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

### story_mode.gui.shared.event_dispatcher.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

### story_mode.gui.shared.event_dispatcher.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

### story_mode.gui.shared.event_dispatcher.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

### story_mode.gui.shared.event_dispatcher.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

### story_mode.gui.shared.event_dispatcher.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

### story_mode.gui.shared.event_dispatcher.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

### story_mode.gui.shared.event_dispatcher.INotificationWindowController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController"
}

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.append

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.postponedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController"
}

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fireReleased"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "awardShown", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "isAnyTaskNotCompleted", 
    "isEnabled", 
    "isEventEntryPointVisible", 
    "isEventMissionSuitable", 
    "isFirstTaskNotCompleted", 
    "isInPrb", 
    "isMissionCompleted", 
    "isMissionLocked", 
    "isMissionTaskCompleted", 
    "isNewNeededForNewbies", 
    "isNewbieGuidanceNeeded", 
    "isOnboarding", 
    "isQuittingBattle", 
    "isSelectedMissionLocked", 
    "isSelectedMissionOnboarding", 
    "isShowActiveModeState", 
    "missions", 
    "needToShowAward", 
    "newMissionIdForNewbies", 
    "onMissionsConfigUpdated", 
    "onOutroVideoComplete", 
    "onSettingsUpdated", 
    "onSyncDataUpdated", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "quitBattle", 
    "selectedMissionId", 
    "setNewForNewbiesSeen", 
    "settings", 
    "startBattleMusic", 
    "startMusic", 
    "stopBattleMusic", 
    "stopMusic", 
    "storyModeInfoPageKey", 
    "switchPrb"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "missionId", 
      "taskId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceStop"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

### story_mode.gui.shared.event_dispatcher.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.shared.event_dispatcher.MissionId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FIVE", 
    "FOUR", 
    "ONE", 
    "SEVEN", 
    "SIX", 
    "THREE", 
    "TWO", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### story_mode.gui.shared.event_dispatcher.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### story_mode.gui.shared.event_dispatcher.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.SFViewLoadParams"
}

### story_mode.gui.shared.event_dispatcher.UseStoryModeFading

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_fadeManager"
  ], 
  "bases": [
    "gui.impl.common.fade_manager.UseFading"
  ]
}

### story_mode.gui.shared.event_dispatcher.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.shared.event_dispatcher.WindowNotificationCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_WindowNotificationCommand__window", 
    "execute", 
    "fini", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

### story_mode.gui.shared.event_dispatcher.WindowNotificationCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.WindowNotificationCommand.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.WindowNotificationCommand.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_isLoaded", 
    "_sessionProvider", 
    "arenaLoadCompleted", 
    "isLoaded"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher._logger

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

### story_mode.gui.shared.event_dispatcher.getIntroVideoSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/model/video_settings_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.getLogger

- Kind: function
- Signature: (name=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.ifNotArenaLoaded

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.isViewLoaded

- Kind: function
- Signature: (layoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "layoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.sendViewLoadedEvent

- Kind: function
- Signature: (layoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "layoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.showBattleResultWindow

- Kind: function
- Signature: (arenaUniqueId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaUniqueId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.showCongratulationsWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.shared.event_dispatcher.showEpilogueWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.shared.event_dispatcher.showEventWelcomeWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.showIntro

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.shared.event_dispatcher.showIntroVideo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.shared.event_dispatcher.showNewbieAdvertisingWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.shared.event_dispatcher.showOnboardingBattleResultWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.shared.event_dispatcher.showOutroVideo

- Kind: function
- Signature: (missionId, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "missionId", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.showPrebattleAndGoToQueue

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.shared.event_dispatcher.showPrebattleWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.shared.event_dispatcher.showQueueWindow

- Kind: function
- Signature: (isSkipButtonVisible=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isSkipButtonVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.event_dispatcher.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 39, 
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

- story_mode.gui.shared.event_dispatcher.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.IArenaLoadController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IArenaLoadController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IArenaLoadController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IArenaLoadController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IArenaLoadController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IArenaLoadController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.exit (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.getCtx (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.start (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.stop (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.battleCache (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.dynamic (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.invitations (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.shared (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.IGuiLoader — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IGuiLoader.fini (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IGuiLoader — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IGuiLoader.init (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IGuiLoader.formatters (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IGuiLoader.layoutManager (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IGuiLoader.resourceManager (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IGuiLoader.scale (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IGuiLoader.systemLocale (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IGuiLoader.tutorial (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IGuiLoader.uiLogger (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IGuiLoader.windowsManager (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.INotificationWindowController.append (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.INotificationWindowController.clear (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.INotificationWindowController.hasLock (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.INotificationWindowController.hasWindow (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.INotificationWindowController.isEnabled (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.INotificationWindowController.isExecuting (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.INotificationWindowController.lock (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.INotificationWindowController.postponeActive (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.INotificationWindowController.unlock (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.INotificationWindowController.postponedCount (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.MissionId — INHERITS → enum.IntEnum (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.SFViewLoadParams — DECLARES_PROPERTY → story_mode.gui.shared.event_dispatcher.SFViewLoadParams.uiImpl (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.UseStoryModeFading — INHERITS → gui.impl.common.fade_manager.UseFading (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.WindowNotificationCommand.execute (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.WindowNotificationCommand.fini (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher.WindowNotificationCommand.init (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.WindowNotificationCommand — INHERITS → gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker.arenaLoadCompleted (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker — DECLARES_METHOD → story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker.isLoaded (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- story_mode.gui.shared.event_dispatcher — IMPORTS → gui.shared.events (Runtime module namespace reference)
- story_mode.gui.shared.event_dispatcher — IMPORTS → helpers.dependency (Runtime module namespace reference)
- story_mode.gui.shared.event_dispatcher — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:22Z | runtime_introspection | Read-only REPL inventory: 144 symbols and 128 relationships.
