# last_stand.gui.impl.lobby.ls_helpers.platoon_helpers runtime API

- Module: last_stand.gui.impl.lobby.ls_helpers.platoon_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:00:38Z
- Symbols: 104
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_UNIT_DIFFICULTY_LEVELS", 
    "QUEUE_TYPE_TO_DIFFICULTY_LEVEL", 
    "R", 
    "UNIT_DIFFICULTY_LEVELS_KEY", 
    "UNIT_LS_EXTRA_DATA_KEY", 
    "UNIT_ROLE", 
    "UnitEntity", 
    "absolute_import", 
    "backport", 
    "getPlatoonSlotsData", 
    "slotsPlayerSortKey", 
    "vo_converters"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UNIT_DIFFICULTY_LEVELS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UNIT_LS_EXTRA_DATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UNIT_ROLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ADD_REMOVE_MEMBERS", 
    "AUTO_SEARCH", 
    "CAN_LEAD", 
    "CAN_USE_BOOST_EQUIPMENTS", 
    "CAN_USE_EXTRA_EQUIPMENTS", 
    "CHANGE_LEADERSHIP", 
    "CHANGE_ROSTER", 
    "COMMANDER_UPDATES", 
    "CREATOR", 
    "DEFAULT", 
    "INVITED", 
    "INVITE_KICK_PLAYERS", 
    "IN_ARENA", 
    "IN_AUTO_SEARCH", 
    "LEGIONARY", 
    "MANAGER", 
    "NON_IDLE", 
    "NO_LEGIONARY_CANDIDATES", 
    "OFFLINE", 
    "PRE_ARENA", 
    "SELF_ONLY", 
    "SELF_UNLOCKED", 
    "SOCIAL_ROLES", 
    "START_STOP_BATTLE"
  ], 
  "bases": []
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 97, 
  "attribute_names": [
    "_addClientUnitListeners", 
    "_assign", 
    "_buildPermissions", 
    "_clearVehicle", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createCooldownManager", 
    "_createRequestProcessor", 
    "_createRosterSettings", 
    "_createVehicelsWatcher", 
    "_doStartBattleRequest", 
    "_doStopBattleRequest", 
    "_getRequestHandlers", 
    "_getRequestProcessor", 
    "_getTimeLeftInIdle", 
    "_isInCoolDown", 
    "_reassign", 
    "_removeClientUnitListeners", 
    "_resetPlayerReadiness", 
    "_setReady", 
    "_setVehicle", 
    "_switchActionsValidator", 
    "_switchRosterSettings", 
    "_unassign", 
    "addListener", 
    "assign", 
    "changeComment", 
    "changeDivision", 
    "changeOpened", 
    "closeSlot", 
    "doAction", 
    "doAutoSearch", 
    "doBattleQueue", 
    "doLeadershipNotificationShown", 
    "exitFromQueue", 
    "fini", 
    "getCandidates", 
    "getCensoredComment", 
    "getComment", 
    "getConfirmDialogMeta", 
    "getCooldownTime", 
    "getExtra", 
    "getFlags", 
    "getID", 
    "getMembers", 
    "getPermissions", 
    "getPlayerInfo", 
    "getPlayers", 
    "getReadyStates", 
    "getRoster", 
    "getRosterType", 
    "getShowLeadershipNotification", 
    "getSlotState", 
    "getStats", 
    "getUnit", 
    "getVehiclesInfo", 
    "giveLeadership", 
    "hasLockedState", 
    "init", 
    "initEvents", 
    "invite", 
    "isDynamic", 
    "isInQueue", 
    "isPlayerJoined", 
    "isVehiclesReadyToBattle", 
    "kick", 
    "leave", 
    "lock", 
    "rejoin", 
    "resetPlayerReadiness", 
    "resetPlayerState", 
    "restore", 
    "setPlayerReady", 
    "setReserve", 
    "setRostersSlots", 
    "setVehicle", 
    "setVehicleList", 
    "showGUI", 
    "togglePlayerReadyAction", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitFlagsChanged", 
    "unit_onUnitMembersListChanged", 
    "unit_onUnitPlayerAdded", 
    "unit_onUnitPlayerInfoChanged", 
    "unit_onUnitPlayerProfileVehicleChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitPlayerVehDictChanged", 
    "unit_onUnitPlayersListChanged", 
    "unit_onUnitReadyMaskChanged", 
    "unit_onUnitRosterChanged", 
    "unit_onUnitSearchFlagsChanged", 
    "unit_onUnitSettingChanged", 
    "unit_onUnitSizeChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged", 
    "validateLevels"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitEntity"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._addClientUnitListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._assign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._buildPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "roles", 
      "flags", 
      "isCurrentPlayer", 
      "isPlayerReady", 
      "hasLockedState"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._clearVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createCooldownManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createRequestProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createVehicelsWatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._doStartBattleRequest

- Kind: method
- Signature: (self, ctx, flags, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "flags", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._doStopBattleRequest

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._getRequestHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._getRequestProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._getTimeLeftInIdle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._isInCoolDown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestType", 
      "callback", 
      "coolDown"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._reassign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._removeClientUnitListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._resetPlayerReadiness

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._setReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._switchActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._switchRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._unassign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.assign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.changeComment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.changeDivision

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.changeOpened

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.closeSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.doAutoSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "userFilterFlags"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.doBattleQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.doLeadershipNotificationShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getCandidates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getCensoredComment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getComment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getCooldownTime

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getExtra

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getFlags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getMembers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1029, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getPlayerInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getPlayers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getReadyStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getRoster

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1069, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getRosterType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1061, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getShowLeadershipNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getSlotState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIdx", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "safe"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getVehiclesInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.giveLeadership

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 946, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.initEvents

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.invite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.isDynamic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.isPlayerJoined

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.isVehiclesReadyToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.kick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.lock

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.resetPlayerReadiness

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.restore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setPlayerReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setReserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setRostersSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setVehicleList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.togglePlayerReadyAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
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

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitExtraChanged

- Kind: method
- Signature: (self, extras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extras"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitFlagsChanged

- Kind: method
- Signature: (self, prevFlags, nextFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevFlags", 
      "nextFlags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerAdded

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "playerData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "playerData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2091, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerProfileVehicleChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerRemoved

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "playerData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerRoleChanged

- Kind: method
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playerID", 
      "prevRoleFlags", 
      "nextRoleFlags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2039, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerVehDictChanged

- Kind: method
- Signature: (self, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitReadyMaskChanged

- Kind: method
- Signature: (self, prevMask, nextMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevMask", 
      "nextMask"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitSearchFlagsChanged

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitSettingChanged

- Kind: method
- Signature: (self, opCode, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "opCode", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitVehicleChanged

- Kind: method
- Signature: (self, dbID, vehInvID, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehInvID", 
      "vehTypeCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 1959, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.validateLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/entity.py", 
    "first_line": 954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.getPlatoonSlotsData

- Kind: function
- Signature: (entity, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "entity", 
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/platoon_helpers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.slotsPlayerSortKey

- Kind: function
- Signature: (slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/platoon_helpers.py", 
    "first_line": 13, 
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

- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._addClientUnitListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._assign (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._buildPermissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._clearVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createActionsHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createCooldownManager (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createRequestProcessor (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createRosterSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createVehicelsWatcher (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._doStartBattleRequest (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._doStopBattleRequest (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._getRequestHandlers (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._getRequestProcessor (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._getTimeLeftInIdle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._isInCoolDown (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._reassign (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._removeClientUnitListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._resetPlayerReadiness (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._setReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._setVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._switchActionsValidator (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._switchRosterSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._unassign (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.addListener (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.assign (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.changeComment (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.changeDivision (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.changeOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.closeSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.doAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.doAutoSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.doBattleQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.doLeadershipNotificationShown (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.exitFromQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getCandidates (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getCensoredComment (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getComment (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getConfirmDialogMeta (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getCooldownTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getExtra (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getID (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getMembers (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getPermissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getPlayerInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getPlayers (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getReadyStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getRoster (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getRosterType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getShowLeadershipNotification (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getSlotState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getStats (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getUnit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getVehiclesInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.giveLeadership (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.hasLockedState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.initEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.invite (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.isDynamic (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.isInQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.isPlayerJoined (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.isVehiclesReadyToBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.kick (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.leave (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.lock (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.rejoin (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.resetPlayerReadiness (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.resetPlayerState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.restore (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setPlayerReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setReserve (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setRostersSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setVehicleList (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.showGUI (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.togglePlayerReadyAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitMembersListChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerAdded (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerInfoChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerVehDictChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayersListChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitReadyMaskChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitSearchFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitSettingChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitSizeChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.validateLevels (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity — INHERITS → gui.prb_control.entities.base.unit.entity._UnitEntity (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers — IMPORTS → gui.Scaleform.daapi.view.lobby.rally.vo_converters (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:00:38Z | runtime_introspection | Read-only REPL inventory: 104 symbols and 100 relationships.
