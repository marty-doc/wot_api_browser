# gui.Scaleform.daapi.view.lobby.trainings.training_room runtime API

- Module: gui.Scaleform.daapi.view.lobby.trainings.training_room
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:35:53Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.trainings.training_room

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ChannelCarouselEvent", 
    "EVENT_BUS_SCOPE", 
    "MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_ROSTER", 
    "PREBATTLE_TYPE", 
    "R", 
    "REQUEST_TYPE", 
    "SFViewLoadParams", 
    "SPECIAL_CLIENT_WINDOWS", 
    "TrainingRoom", 
    "TrainingRoomBase", 
    "TrainingSettingsCtx", 
    "absolute_import", 
    "channel_num_gen", 
    "events", 
    "g_eventBus", 
    "g_eventDispatcher"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.ChannelCarouselEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLOSE_ALL_EXCEPT_CURRENT", 
    "CLOSE_BUTTON_CLICK", 
    "MINIMIZE_ALL_CHANNELS", 
    "ON_WINDOW_CHANGE_FOCUS", 
    "ON_WINDOW_CHANGE_OPEN_STATE", 
    "OPEN_BUTTON_CLICK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CHANNEL_CAROUSEL_ITEM_TYPE_MESSENGER", 
    "CHANNEL_CAROUSEL_ITEM_TYPE_PREBATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_ALIASES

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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_ROSTER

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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_ROSTER.getRange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_ROSTER", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_TYPE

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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.REQUEST_TYPE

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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.SFViewLoadParams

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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.SPECIAL_CLIENT_WINDOWS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "EPIC_TRAINING_LIST", 
    "EPIC_TRAINING_ROOM", 
    "TRAINING_LIST", 
    "TRAINING_ROOM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_TrainingRoom__updateWindowOpenState", 
    "_addListeners", 
    "_closeWindows", 
    "_dispose", 
    "_handleSetPrebattleCoolDown", 
    "_populate", 
    "_removeListeners", 
    "_showRosters", 
    "_updateTrainingRoom", 
    "onRostersChanged", 
    "showTrainingSettings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._TrainingRoom__updateWindowOpenState

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/training_room.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/training_room.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._closeWindows

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/training_room.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/training_room.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._handleSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/training_room.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/training_room.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/training_room.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._showRosters

- Kind: method
- Signature: (self, entity, rosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "rosters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/training_room.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._updateTrainingRoom

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/training_room.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom.onRostersChanged

- Kind: method
- Signature: (self, entity, rosters, full)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/training_room.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom.showTrainingSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/training_room.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase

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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__battleTypeIcon

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__changeTrainingRoomSettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__currentPlayerEntered

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__doStartTraining

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getAdditionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getCreatorFromRosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getErrorClientMessageData

- Kind: method
- Signature: (self, errorType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getMaxPlayersInTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getPlayersMaxCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__isActorAssigned

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__me_onUserActionReceived

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__showSettings

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__swapTeamsInMinimap

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__trainingArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._closeWindow

- Kind: method
- Signature: (self, windowAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._closeWindows

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._doLeave

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._handleSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._isObserverModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._makeAccountsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._showActionErrorMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._showRosters

- Kind: method
- Signature: (self, entity, rosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._updateStartButton

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._updateTrainingRoom

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canAssignToTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canChangePlayerTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canChangeSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canDestroyRoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canStartBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.changeTeam

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.closeTrainingRoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.getPlayerTeam

- Kind: method
- Signature: (self, accID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onEscape

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onPlayerTeamNumberChanged

- Kind: method
- Signature: (self, entity, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onRostersChanged

- Kind: method
- Signature: (self, entity, rosters, full)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onSettingUpdated

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onTeamStatesReceived

- Kind: method
- Signature: (self, entity, team1State, team2State)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onWindowMinimize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.selectCommonVoiceChat

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.selectObserver

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.showPrebattleInvitationsForm

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.showTrainingSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.startTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.swapTeams

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase", 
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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_TrainingSettingsCtx__arenaTypeID", 
    "_TrainingSettingsCtx__isDevBattle", 
    "_TrainingSettingsCtx__roundLen", 
    "areSettingsChanged", 
    "fetch", 
    "getArenaTypeID", 
    "getRoundLen", 
    "isArenaTypeIDChanged", 
    "isDevBattle", 
    "isRoundLenChanged", 
    "setArenaTypeID", 
    "setRoundLen"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.areSettingsChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.fetch

- Kind: method
- Signature: (cls, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "settings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.getArenaTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.getRoundLen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.isArenaTypeIDChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.isDevBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.isRoundLenChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.setArenaTypeID

- Kind: method
- Signature: (self, arenaTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaTypeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.setRoundLen

- Kind: method
- Signature: (self, roundLen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roundLen"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.g_eventDispatcher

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.trainings.training_room.ChannelCarouselEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_ROSTER — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_ROSTER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.SFViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.training_room.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.SPECIAL_CLIENT_WINDOWS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__battleTypeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__changeTrainingRoomSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__currentPlayerEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__doStartTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getCreatorFromRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getErrorClientMessageData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getMaxPlayersInTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getPlayersMaxCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__isActorAssigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__me_onUserActionReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__showSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__swapTeamsInMinimap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__trainingArenaGuiType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._closeWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._closeWindows (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._doLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._isObserverModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._makeAccountsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._showActionErrorMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._showRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._updateStartButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._updateTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canAssignToTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canChangePlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canChangeSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canDestroyRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canSendInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canStartBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.changeTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.closeTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.getPlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onSettingUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onTeamStatesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.selectCommonVoiceChat (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.selectObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.showPrebattleInvitationsForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.showTrainingSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.startTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.swapTeams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — INHERITS → gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — INHERITS → gui.Scaleform.daapi.view.meta.TrainingRoomBaseMeta.TrainingRoomBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._TrainingRoom__updateWindowOpenState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._closeWindows (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._showRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._updateTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom.showTrainingSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom — INHERITS → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.areSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.fetch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.getArenaTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.getRoundLen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.isArenaTypeIDChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.isRoundLenChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.setArenaTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.setRoundLen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.isDevBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.trainings.training_room — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.training_room — IMPORTS → messenger.ext.channel_num_gen (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:35:53Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 90 relationships.
