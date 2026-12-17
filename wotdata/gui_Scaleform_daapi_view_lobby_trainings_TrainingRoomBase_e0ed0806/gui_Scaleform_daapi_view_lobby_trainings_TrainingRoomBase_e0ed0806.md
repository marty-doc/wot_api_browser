# gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase runtime API

- Module: gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:35:54Z
- Symbols: 298
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "ArenaType", 
    "AssignLegacyCtx", 
    "BATTLE_TYPES", 
    "BATTLE_TYPES_ICONS", 
    "BigWorld", 
    "CTRL_ENTITY_TYPE", 
    "ChangeArenaGuiCtx", 
    "ChangeArenaVoipCtx", 
    "CoolDownEvent", 
    "EVENT_BUS_SCOPE", 
    "GUI_SETTINGS", 
    "HANGAR_LOADING_STATE", 
    "ICONS_SIZES", 
    "IItemsCache", 
    "ILegacyListener", 
    "ILobbyContext", 
    "IStatisticsCollector", 
    "LeavePrbAction", 
    "LobbySubView", 
    "LobbySubViewEnv", 
    "MessengerStorageDescriptor", 
    "OBSERVERS_BONUS_TYPES", 
    "POP_UP_CRITERIA", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_ERRORS", 
    "PREBATTLE_MAX_OBSERVERS_IN_TEAM", 
    "PREBATTLE_ROSTER", 
    "PREBATTLE_SETTING_NAME", 
    "PREBATTLE_TYPE", 
    "PROTO_TYPE", 
    "REQUEST_TYPE", 
    "SFViewLoadParams", 
    "SYSTEM_MESSAGES", 
    "SetPlayerObserverStateCtx", 
    "SetPlayerStateCtx", 
    "SetTeamStateCtx", 
    "SwapTeamsCtx", 
    "SystemMessages", 
    "TRAININGS_SOUND_SPACE", 
    "TrainingEntity", 
    "TrainingRoomBase", 
    "TrainingRoomBaseMeta", 
    "UsersStorage", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "decodeRoster", 
    "dependency", 
    "events", 
    "formatters", 
    "g_eventDispatcher", 
    "g_messengerEvents", 
    "getAllTrainingRoomHandlers", 
    "getPlayersSortKey", 
    "getTrainingRoomHandler", 
    "i18n", 
    "int2roman", 
    "passCensor", 
    "proto_getter", 
    "text_styles", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_AssignLegacyCtx__errorString", 
    "_AssignLegacyCtx__pID", 
    "_AssignLegacyCtx__roster", 
    "getLastErrorString", 
    "getPlayerID", 
    "getRequestType", 
    "getRoster", 
    "onResponseReceived", 
    "setErrorString"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.getLastErrorString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.getRoster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.onResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "errorStr"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.setErrorString

- Kind: method
- Signature: (self, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorString"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ASSAULT", 
    "ASSAULT1", 
    "ASSAULT2", 
    "CLAN", 
    "COMP7", 
    "CTF", 
    "CTF_30X30", 
    "DOMINATION", 
    "DOMINATION_30X30", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_TRAINING", 
    "ESCORT", 
    "EVENT", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FORTIFICATION", 
    "HISTORICAL", 
    "NATION", 
    "NEUTRAL", 
    "RANDOM", 
    "RANKED", 
    "RANKED_10X10", 
    "RESOURCE_POINT", 
    "SQUAD", 
    "TEAM", 
    "TEAM_7X7", 
    "TRAINING", 
    "platoon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.CTRL_ENTITY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaGuiCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaGuiCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaGuiCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ChangeArenaVoipCtx__channels", 
    "getChannels", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx.getChannels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.CoolDownEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_ACTION", 
    "BW_CHAT2", 
    "FORTIFICATION", 
    "GLOBAL", 
    "PREBATTLE", 
    "STRONGHOLD", 
    "WGCG", 
    "WGNP", 
    "XMPP"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.HANGAR_LOADING_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CONNECTED", 
    "COUNT", 
    "DISCONNECTED", 
    "FINISH_LOADING_SPACE", 
    "FINISH_LOADING_TUTORIAL", 
    "FINISH_LOADING_VEHICLE", 
    "HANGAR_READY", 
    "HANGAR_UI_READY", 
    "LOGIN", 
    "QUESTS_SYNC", 
    "SHOW_GUI", 
    "START_LOADING_SPACE", 
    "START_LOADING_TUTORIAL", 
    "START_LOADING_VEHICLE", 
    "TRAINING_UI_READY", 
    "USER_SERVER_SETTINGS_SYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ICONS_SIZES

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerAdded

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerRemoved

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerRosterChanged

- Kind: method
- Signature: (self, entity, actorInfo, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "actorInfo", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "roster", 
      "accountInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerTeamNumberChanged

- Kind: method
- Signature: (self, entity, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPropertyUpdated

- Kind: method
- Signature: (self, entity, propertyName, propertyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "propertyName", 
      "propertyValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onRostersChanged

- Kind: method
- Signature: (self, entity, rosters, full)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "rosters", 
      "full"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onSettingUpdated

- Kind: method
- Signature: (self, entity, settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "settingName", 
      "settingValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onTeamStatesReceived

- Kind: method
- Signature: (self, entity, team1State, team2State)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "team1State", 
      "team2State"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.getSessionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "andStop"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.needCollectSessionData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.needCollectSystemData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.noteHangarLoadingState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "initialState", 
      "showSummaryNow"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.noteLastArenaData

- Kind: method
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "arenaUniqueID", 
      "arenaTeam", 
      "randomEvents", 
      "blArenaPeriod"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.update

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LeavePrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ignoreConfirmation", 
    "isExit", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LobbySubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LobbySubView.setEnvironment

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LobbySubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "app"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/__init__.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LobbySubViewEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.MessengerStorageDescriptor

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
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.MessengerStorageDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.POP_UP_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ERRORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "INSUFFICIENT_ROLE", 
    "INVALID_VEHICLE", 
    "OBSERVERS_LIMIT", 
    "ONSLAUGHT_ROSTER_LIMIT", 
    "PLAYERS_LIMIT", 
    "PROHIBITED_ARENA_TYPE", 
    "ROSTER_LIMIT"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_MAX_OBSERVERS_IN_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ROSTER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "ASSIGNED", 
    "ASSIGNED_IN_TEAM1", 
    "ASSIGNED_IN_TEAM2", 
    "PREBATTLE_RANGES", 
    "UNASSIGNED", 
    "UNASSIGNED_IN_TEAM1", 
    "UNASSIGNED_IN_TEAM2", 
    "UNKNOWN", 
    "getRange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ROSTER.getRange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ROSTER", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "pbType", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_SETTING_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "ARENA_TYPE_ID", 
    "ARENA_VOIP_CHANNELS", 
    "BATTLES_LIMIT", 
    "BATTLE_TYPE", 
    "COMMENT", 
    "CREATOR", 
    "CURRENT_USER_STATUS", 
    "DEFAULT_ROSTER", 
    "DESTROY_IF_CREATOR_OUT", 
    "DIVISION", 
    "EXTRA_DATA", 
    "IS_OPENED", 
    "LIMITS", 
    "ROUND_LENGTH", 
    "START_TIME", 
    "SWITCH_TEAMS", 
    "VEHICLE_LOCK_MODE", 
    "WINNER_IF_DRAW", 
    "WINS_LIMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SFViewLoadParams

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1490, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Kind: method
- Signature: (cls, extra, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "extra", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.getWalletStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.prebattle_request_name

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unit_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unit_notification

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unit_notification_divisiontype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unit_warnings

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unitbrowser_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SetPlayerObserverStateCtx__isObserver", 
    "doVehicleValidation", 
    "getRequestType", 
    "getVehicleInventoryID", 
    "isObserver"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx.doVehicleValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx.isObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_SetPlayerStateCtx__errorString", 
    "_SetPlayerStateCtx__isInitial", 
    "_SetPlayerStateCtx__isReadyState", 
    "doVehicleValidation", 
    "getLastErrorString", 
    "getRequestType", 
    "getVehicleInventoryID", 
    "isInitial", 
    "isReadyState", 
    "onResponseReceived", 
    "setErrorString", 
    "silently"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.doVehicleValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.getLastErrorString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.isReadyState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.onResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "errorStr"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.setErrorString

- Kind: method
- Signature: (self, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorString"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SetTeamStateCtx__gamePlayMask", 
    "_SetTeamStateCtx__isReadyState", 
    "_SetTeamStateCtx__team", 
    "getGamePlayMask", 
    "getRequestType", 
    "getTeam", 
    "isReadyState"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx.getGamePlayMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx.getTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx.isReadyState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SwapTeamsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SwapTeamsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SwapTeamsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TRAININGS_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_TrainingEntity__enterTrainingRoom", 
    "_TrainingEntity__onPlayerReady", 
    "_TrainingEntity__onSettingChanged", 
    "_TrainingEntity__updateTrainingLimits", 
    "_TrainingEntity__updateVehiclesWatcher", 
    "_TrainingEntity__validateStatus", 
    "_createActionsValidator", 
    "_setPlayerReady", 
    "_validateStatusIfModeChanged", 
    "assign", 
    "canPlayerDoAction", 
    "changeArenaGui", 
    "changeArenaVoip", 
    "changeSettings", 
    "changeUserObserverStatus", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getRosters", 
    "getTeamLimits", 
    "hasGUIPage", 
    "init", 
    "prb_onPlayerStateChanged", 
    "prb_onPropertyUpdated", 
    "resetPlayerState", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__enterTrainingRoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInitial"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__onPlayerReady

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__onSettingChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "record", 
      "errorCode", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__updateTrainingLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__updateVehiclesWatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__validateStatus

- Kind: method
- Signature: (self, resetResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resetResult"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._setPlayerReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._validateStatusIfModeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.assign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.canPlayerDoAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.changeArenaGui

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.changeArenaVoip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.changeSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.changeUserObserverStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "clientPrb", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.getRosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keys"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.getTeamLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.hasGUIPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientPrb", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.prb_onPlayerStateChanged

- Kind: method
- Signature: (self, pID, roster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pID", 
      "roster"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.prb_onPropertyUpdated

- Kind: method
- Signature: (self, propertyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "propertyName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_TrainingRoomBase__battleTypeIcon", 
    "_TrainingRoomBase__changeTrainingRoomSettings", 
    "_TrainingRoomBase__currentPlayerEntered", 
    "_TrainingRoomBase__doStartTraining", 
    "_TrainingRoomBase__getAdditionalInfo", 
    "_TrainingRoomBase__getCreatorFromRosters", 
    "_TrainingRoomBase__getErrorClientMessageData", 
    "_TrainingRoomBase__getMaxPlayersInTeam", 
    "_TrainingRoomBase__getPlayersMaxCount", 
    "_TrainingRoomBase__isActorAssigned", 
    "_TrainingRoomBase__me_onUserActionReceived", 
    "_TrainingRoomBase__showSettings", 
    "_TrainingRoomBase__swapTeamsInMinimap", 
    "_TrainingRoomBase__trainingArenaGuiType", 
    "_addListeners", 
    "_closeWindow", 
    "_closeWindows", 
    "_dispose", 
    "_doLeave", 
    "_handleSetPrebattleCoolDown", 
    "_isObserverModeEnabled", 
    "_makeAccountsData", 
    "_populate", 
    "_removeListeners", 
    "_showActionErrorMessage", 
    "_showRosters", 
    "_updateStartButton", 
    "_updateTrainingRoom", 
    "bwProto", 
    "canAssignToTeam", 
    "canChangePlayerTeam", 
    "canChangeSetting", 
    "canDestroyRoom", 
    "canSendInvite", 
    "canStartBattle", 
    "changeTeam", 
    "closeTrainingRoom", 
    "getPlayerTeam", 
    "itemsCache", 
    "lobbyContext", 
    "onEscape", 
    "onFocusIn", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived", 
    "onTryClosing", 
    "onWindowMinimize", 
    "selectCommonVoiceChat", 
    "selectObserver", 
    "showPrebattleInvitationsForm", 
    "showTrainingSettings", 
    "startTraining", 
    "statsCollector", 
    "swapTeams", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.TrainingRoomBaseMeta.TrainingRoomBaseMeta", 
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__battleTypeIcon

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__changeTrainingRoomSettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__currentPlayerEntered

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__doStartTraining

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getAdditionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getCreatorFromRosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getErrorClientMessageData

- Kind: method
- Signature: (self, errorType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getMaxPlayersInTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getPlayersMaxCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__isActorAssigned

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__me_onUserActionReceived

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "user", 
      "shadowMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__showSettings

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__swapTeamsInMinimap

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__trainingArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._closeWindow

- Kind: method
- Signature: (self, windowAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "windowAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._closeWindows

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._doLeave

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._handleSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._isObserverModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._makeAccountsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accounts", 
      "rLabel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._showActionErrorMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._showRosters

- Kind: method
- Signature: (self, entity, rosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "rosters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._updateStartButton

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._updateTrainingRoom

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canAssignToTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canChangePlayerTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canChangeSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canDestroyRoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canStartBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.changeTeam

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.closeTrainingRoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.getPlayerTeam

- Kind: method
- Signature: (self, accID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onEscape

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "roster", 
      "accountInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onPlayerTeamNumberChanged

- Kind: method
- Signature: (self, entity, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onRostersChanged

- Kind: method
- Signature: (self, entity, rosters, full)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "rosters", 
      "full"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onSettingUpdated

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onTeamStatesReceived

- Kind: method
- Signature: (self, entity, team1State, team2State)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "team1State", 
      "team2State"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onWindowMinimize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.selectCommonVoiceChat

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.selectObserver

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.showPrebattleInvitationsForm

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.showTrainingSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.startTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.swapTeams

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "as_disableControlsS", 
    "as_enabledCloseButtonS", 
    "as_setArenaVoipChannelsS", 
    "as_setInfoS", 
    "as_setObserverS", 
    "as_setOtherS", 
    "as_setPlayerStateInOtherS", 
    "as_setPlayerStateInTeam1S", 
    "as_setPlayerStateInTeam2S", 
    "as_setPlayerTagsInOtherS", 
    "as_setPlayerTagsInTeam1S", 
    "as_setPlayerTagsInTeam2S", 
    "as_setStartButtonStateS", 
    "as_setTeam1S", 
    "as_setTeam2S", 
    "as_startCoolDownObserverS", 
    "as_startCoolDownSettingS", 
    "as_startCoolDownSwapButtonS", 
    "as_startCoolDownVoiceChatS", 
    "as_updateCommentS", 
    "as_updateMapS", 
    "as_updateTimeoutS", 
    "canAssignToTeam", 
    "canChangePlayerTeam", 
    "canChangeSetting", 
    "canDestroyRoom", 
    "canSendInvite", 
    "canStartBattle", 
    "changeTeam", 
    "closeTrainingRoom", 
    "getPlayerTeam", 
    "onEscape", 
    "selectCommonVoiceChat", 
    "selectObserver", 
    "showPrebattleInvitationsForm", 
    "showTrainingSettings", 
    "startTraining", 
    "swapTeams"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_disableControlsS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_enabledCloseButtonS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setArenaVoipChannelsS

- Kind: method
- Signature: (self, arenaVoipChannels)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVoipChannels"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setInfoS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setObserverS

- Kind: method
- Signature: (self, isObserver)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isObserver"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setOtherS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerStateInOtherS

- Kind: method
- Signature: (self, uid, stateString, vContourIcon, vShortName, vLevel, igrType, badgeVisualVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "uid", 
      "stateString", 
      "vContourIcon", 
      "vShortName", 
      "vLevel", 
      "igrType", 
      "badgeVisualVO"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerStateInTeam1S

- Kind: method
- Signature: (self, uid, stateString, vContourIcon, vShortName, vLevel, igrType, badgeVisualVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "uid", 
      "stateString", 
      "vContourIcon", 
      "vShortName", 
      "vLevel", 
      "igrType", 
      "badgeVisualVO"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerStateInTeam2S

- Kind: method
- Signature: (self, uid, stateString, vContourIcon, vShortName, vLevel, igrType, badgeVisualVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "uid", 
      "stateString", 
      "vContourIcon", 
      "vShortName", 
      "vLevel", 
      "igrType", 
      "badgeVisualVO"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerTagsInOtherS

- Kind: method
- Signature: (self, uid, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "tags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerTagsInTeam1S

- Kind: method
- Signature: (self, uid, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "tags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerTagsInTeam2S

- Kind: method
- Signature: (self, uid, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "tags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setStartButtonStateS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enabled", 
      "tooltip"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setTeam1S

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setTeam2S

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_startCoolDownObserverS

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_startCoolDownSettingS

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_startCoolDownSwapButtonS

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_startCoolDownVoiceChatS

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_updateCommentS

- Kind: method
- Signature: (self, commentStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "commentStr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_updateMapS

- Kind: method
- Signature: (self, arenaTypeID, maxPlayersCount, arenaName, title, arenaSubType, descriptionStr, battleTypeIco, additionalInfo, isObserverModeEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "maxPlayersCount", 
      "arenaName", 
      "title", 
      "arenaSubType", 
      "descriptionStr", 
      "battleTypeIco", 
      "additionalInfo", 
      "isObserverModeEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_updateTimeoutS

- Kind: method
- Signature: (self, roundLenString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roundLenString"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canAssignToTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canChangePlayerTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canChangeSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canDestroyRoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canStartBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.changeTeam

- Kind: method
- Signature: (self, accID, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accID", 
      "slot"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.closeTrainingRoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.getPlayerTeam

- Kind: method
- Signature: (self, accID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.onEscape

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.selectCommonVoiceChat

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.selectObserver

- Kind: method
- Signature: (self, isObserver)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isObserver"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.showPrebattleInvitationsForm

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.showTrainingSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.startTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.swapTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingRoomBaseMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "exclude", 
      "include"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exCurrent"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "includeEmpty"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userID", 
      "protoType", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tags", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "members"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "category", 
      "name", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.WindowLayer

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.decodeRoster

- Kind: function
- Signature: (roster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "roster"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/prebattle_shared.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.getAllTrainingRoomHandlers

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
    "filename": "scripts/client/gui/training_room_external_handlers.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.getPlayersSortKey

- Kind: function
- Signature: (playerSortKeyType=1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "playerSortKeyType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/prb_control/items/prb_items.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.getTrainingRoomHandler

- Kind: function
- Signature: (guiType=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "guiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/training_room_external_handlers.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.passCensor

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/__init__.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.proto_getter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.getLastErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.getPlayerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.getRoster (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.onResponseReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.setErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.BATTLE_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.CTRL_ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaGuiCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaGuiCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaGuiCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx.getChannels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.CoolDownEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.HANGAR_LOADING_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ICONS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPropertyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onSettingUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onTeamStatesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.getSessionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.getStatistics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.update (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LeavePrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LobbySubViewEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LobbySubView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LobbySubView — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.MessengerStorageDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.POP_UP_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ROSTER — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ROSTER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_SETTING_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SFViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx.isObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.getLastErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.isInitial (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.isReadyState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.onResponseReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.setErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx.getGamePlayMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx.getTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx.isReadyState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SwapTeamsCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SwapTeamsCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SwapTeamsCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__enterTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__onPlayerReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__onSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__updateTrainingLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__updateVehiclesWatcher (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__validateStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._createActionsValidator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._setPlayerReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._validateStatusIfModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.assign (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.canPlayerDoAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.changeArenaGui (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.changeArenaVoip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.changeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.changeUserObserverStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.doSelectAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.getRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.getTeamLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.hasGUIPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.prb_onPropertyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.resetPlayerState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.showGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity — INHERITS → gui.prb_control.entities.base.legacy.entity.LegacyEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_disableControlsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_enabledCloseButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setArenaVoipChannelsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setObserverS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setOtherS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerStateInOtherS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerStateInTeam1S (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerStateInTeam2S (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerTagsInOtherS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerTagsInTeam1S (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerTagsInTeam2S (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setStartButtonStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setTeam1S (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setTeam2S (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_startCoolDownObserverS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_startCoolDownSettingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_startCoolDownSwapButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_startCoolDownVoiceChatS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_updateCommentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_updateMapS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_updateTimeoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canAssignToTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canChangePlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canChangeSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canDestroyRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canSendInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canStartBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.changeTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.closeTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.getPlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.onEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.selectCommonVoiceChat (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.selectObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.showPrebattleInvitationsForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.showTrainingSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.startTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.swapTeams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__battleTypeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__changeTrainingRoomSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__currentPlayerEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__doStartTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getCreatorFromRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getErrorClientMessageData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getMaxPlayersInTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getPlayersMaxCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__isActorAssigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__me_onUserActionReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__showSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__swapTeamsInMinimap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__trainingArenaGuiType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._closeWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._closeWindows (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._doLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._isObserverModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._makeAccountsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._showActionErrorMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._showRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._updateStartButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._updateTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canAssignToTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canChangePlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canChangeSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canDestroyRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canSendInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canStartBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.changeTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.closeTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.getPlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onSettingUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onTeamStatesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.selectCommonVoiceChat (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.selectObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.showPrebattleInvitationsForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.showTrainingSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.startTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.swapTeams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — INHERITS → gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — INHERITS → gui.Scaleform.daapi.view.meta.TrainingRoomBaseMeta.TrainingRoomBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage._getCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage._setCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.addUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.isClanMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.reduce (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.removeTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.removeUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.setUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.switch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.proto_getter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.proto_getter.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase — IMPORTS → ArenaType (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase — IMPORTS → gui.Scaleform.daapi.view.lobby.trainings.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:35:54Z | runtime_introspection | Read-only REPL inventory: 298 symbols and 297 relationships.
