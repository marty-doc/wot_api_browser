# gui.battle_control.controllers.prebattle_highlights.pbh_helpers runtime API

- Module: gui.battle_control.controllers.prebattle_highlights.pbh_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:26Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "CONST_CONTAINER", 
    "IBattleSessionProvider", 
    "PbhAnchorData", 
    "PbhSounds", 
    "PyPrefabPathComponent", 
    "TANK_POS_TEMPLATE", 
    "TransformComponent", 
    "_PBH_ANCHOR_TAG", 
    "_PBH_PET_ANCHOR_TEMPLATE", 
    "_PBH_PREFAB_TAG", 
    "_PBH_SPACE_PREFAB_TAG", 
    "_logger", 
    "absolute_import", 
    "first", 
    "getGlobalTagStorage", 
    "getPbhAnchorData", 
    "getPbhPetAnchorGo", 
    "getPbhPrefabGo", 
    "getPbhSpacePrefab", 
    "getPointTransformComponent", 
    "getSpaceID", 
    "logging", 
    "namedtuple", 
    "replace_none_kwargs", 
    "timeUntilEndOfPeriod", 
    "typing"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider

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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PbhAnchorData(go, prefabPath)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "go", 
    "prefabPath"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PbhAnchorData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PbhAnchorData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData.go

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData.prefabPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ENTER_EVENT", 
    "ESC_EVENT", 
    "EXIT_EVENT", 
    "GROUP", 
    "GROUP_OFF", 
    "GROUP_ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PyPrefabPathComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "prefabPath", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TANK_POS_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "position", 
    "rotation", 
    "rotationPYR", 
    "rotationYPR", 
    "scale", 
    "transform", 
    "worldPosition", 
    "worldRotation", 
    "worldRotationPYR", 
    "worldRotationYPR", 
    "worldScale", 
    "worldTransform"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.rotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.rotationPYR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.rotationYPR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.transform

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldRotationPYR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldRotationYPR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldTransform

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers._PBH_ANCHOR_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers._PBH_PET_ANCHOR_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers._PBH_PREFAB_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers._PBH_SPACE_PREFAB_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers._logger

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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.getGlobalTagStorage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getGlobalTagStorage(spaceID: int) -> GenericComponents.GlobalTagStorage


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getGlobalTagStorage(spaceID: int) -> GenericComponents.GlobalTagStorage\n", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.getPbhAnchorData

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
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_helpers.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.getPbhPetAnchorGo

- Kind: function
- Signature: (position, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "position", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_helpers.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.getPbhPrefabGo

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
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_helpers.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.getPbhSpacePrefab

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
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_helpers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.getPointTransformComponent

- Kind: function
- Signature: (position, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "position", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_helpers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.getSpaceID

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
    "filename": "scripts/client/gui/battle_control/avatar_getter.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.replace_none_kwargs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.timeUntilEndOfPeriod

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData._asdict (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData._make (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData._replace (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData.go (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData.prefabPath (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PyPrefabPathComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.position (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.rotation (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.rotationPYR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.rotationYPR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.scale (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.transform (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldPosition (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldRotation (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldRotationPYR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldRotationYPR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldScale (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldTransform (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.replace_none_kwargs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:26Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 69 relationships.
