# frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list runtime API

- Module: frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:56Z
- Symbols: 43
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_TYPES", 
    "ChannelCarouselEvent", 
    "EVENT_BUS_SCOPE", 
    "EpicBattlesList", 
    "EpicTrainingSettingsCtx", 
    "JoinEpicBattleTrainingCtx", 
    "MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES", 
    "POP_UP_CRITERIA", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_TYPE", 
    "R", 
    "SFViewLoadParams", 
    "SPECIAL_CLIENT_WINDOWS", 
    "TrainingsListBase", 
    "WindowLayer", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "channel_num_gen", 
    "events", 
    "g_eventBus", 
    "g_eventDispatcher"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.BATTLE_TYPES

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.ChannelCarouselEvent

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EVENT_BUS_SCOPE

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EpicBattlesList__updateWindowOpenState", 
    "_dispose", 
    "_getViewData", 
    "_populate", 
    "createTrainingRequest", 
    "joinTrainingRequest"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList._EpicBattlesList__updateWindowOpenState

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battles_list.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battles_list.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList._getViewData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battles_list.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battles_list.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList.createTrainingRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battles_list.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList.joinTrainingRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList", 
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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_EpicTrainingSettingsCtx__arenaTypeID", 
    "_EpicTrainingSettingsCtx__roundLen", 
    "areSettingsChanged", 
    "fetch", 
    "getArenaTypeID", 
    "getRoundLen", 
    "isArenaTypeIDChanged", 
    "isRoundLenChanged", 
    "setArenaTypeID", 
    "setRoundLen"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.areSettingsChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.fetch

- Kind: method
- Signature: (cls, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.getArenaTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.getRoundLen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.isArenaTypeIDChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.isRoundLenChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.setArenaTypeID

- Kind: method
- Signature: (self, arenaTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.setRoundLen

- Kind: method
- Signature: (self, roundLen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roundLen"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.JoinEpicBattleTrainingCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.POP_UP_CRITERIA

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.PREBATTLE_ALIASES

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.PREBATTLE_TYPE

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.SFViewLoadParams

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.SFViewLoadParams"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.SPECIAL_CLIENT_WINDOWS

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_TrainingsListBase__doLeave", 
    "_TrainingsListBase__setViewData", 
    "_createTrainingRoom", 
    "_dispose", 
    "_getViewData", 
    "_lobbyContext", 
    "_populate", 
    "onEscape", 
    "onLeave", 
    "onLegacyListReceived", 
    "onWindowMinimize", 
    "sendData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.TrainingFormMeta.TrainingFormMeta", 
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._TrainingsListBase__doLeave

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase", 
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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._TrainingsListBase__setViewData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/trainings_list_base.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._createTrainingRoom

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase", 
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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/trainings_list_base.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._getViewData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/trainings_list_base.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/trainings_list_base.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.onEscape

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/trainings_list_base.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.onLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/trainings_list_base.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.onLegacyListReceived

- Kind: method
- Signature: (self, prebattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/trainings_list_base.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.onWindowMinimize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/trainings_list_base.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.sendData

- Kind: method
- Signature: (self, listData, playersTotal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "listData", 
      "playersTotal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/trainings_list_base.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.WindowLayer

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.adisp_process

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.g_eventDispatcher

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

- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.BATTLE_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.ChannelCarouselEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList._EpicBattlesList__updateWindowOpenState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList._getViewData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList.createTrainingRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList.joinTrainingRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList — INHERITS → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.areSettingsChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.fetch (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.getArenaTypeID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.getRoundLen (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.isArenaTypeIDChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.isRoundLenChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.setArenaTypeID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.setRoundLen (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.JoinEpicBattleTrainingCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.POP_UP_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.PREBATTLE_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.SFViewLoadParams — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.SFViewLoadParams.uiImpl (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.SPECIAL_CLIENT_WINDOWS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._TrainingsListBase__doLeave (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._TrainingsListBase__setViewData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._createTrainingRoom (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._getViewData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.onEscape (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.onLeave (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.onLegacyListReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.onWindowMinimize (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.sendData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase — INHERITS → gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase — INHERITS → gui.Scaleform.daapi.view.meta.TrainingFormMeta.TrainingFormMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list — IMPORTS → gui.shared.events (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list — IMPORTS → messenger.ext.channel_num_gen (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:56Z | runtime_introspection | Read-only REPL inventory: 43 symbols and 45 relationships.
