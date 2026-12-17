# story_mode.gui.game_control.story_mode_controller runtime API

- Module: story_mode.gui.game_control.story_mode_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:01Z
- Symbols: 606
- Resources: 0

## Runtime symbols

### story_mode.gui.game_control.story_mode_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountCommands", 
    "AccountSyncData", 
    "BattleMetricsLogger", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "EventMissionSelector", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "IAppLoader", 
    "IBattleResultsService", 
    "IBattleSessionProvider", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILobbyContext", 
    "INFO_PAGE_STORY_MODE", 
    "INFO_PAGE_STORY_MODE_EVENT", 
    "ISettingsCore", 
    "IStatisticsCollector", 
    "IStoryModeController", 
    "IUILoggingCore", 
    "IWebController", 
    "LOGGER_NAME", 
    "MissionId", 
    "MissionModel", 
    "MissionType", 
    "MissionsModel", 
    "OnceOnlyHints", 
    "OverrideData", 
    "PLAYER_TEAM_RESULT", 
    "PREBATTLE_ACTION_NAME", 
    "PROGRESS_PDATA_KEY", 
    "PrbAction", 
    "QUEUE_TYPE", 
    "R", 
    "RequestResultsContext", 
    "SM_CONGRATULATIONS_MESSAGE", 
    "SOUND_REMAPPING", 
    "STORY_MODE_AB_FEATURE", 
    "STORY_MODE_BONUS_TYPES", 
    "STORY_MODE_PDATA_KEY", 
    "SYS_MESSAGE_TYPE", 
    "ServerSettings", 
    "SettingsModel", 
    "SoundsController", 
    "StoryModeController", 
    "StoryModeNameFormatter", 
    "StoryModeOverrideData", 
    "UseStoryModeFading", 
    "VIEW_ALIAS", 
    "WWISE", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "app_loader", 
    "dependency", 
    "eventEntryPointValidator", 
    "events", 
    "g_eventBus", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "g_prbLoader", 
    "getClientSettings", 
    "getLogger", 
    "getMissionNewSeenId", 
    "isMissionCompleted", 
    "isMissionDisabledByABGroup", 
    "isNewbieAdvertisingScreenSeen", 
    "isPlayerAccount", 
    "isPlayerAvatar", 
    "isTaskCompleted", 
    "missionsSchema", 
    "newbieEntryPointValidator", 
    "prbDispatcherProperty", 
    "prbEntityProperty", 
    "setMissionNewSeenId", 
    "settingsSchema", 
    "showNewbieAdvertisingWindow", 
    "synchronizeDicts", 
    "typing", 
    "viewitems"
  ]
}

### story_mode.gui.game_control.story_mode_controller.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_defaultLogger", 
    "_loggers", 
    "initialize", 
    "log", 
    "statsCollector"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/performance/battle/loggers.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger.log

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.game_control.story_mode_controller.EVENT_BUS_SCOPE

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

### story_mode.gui.game_control.story_mode_controller.EventMissionSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLES_COUNT", 
    "DEFAULT", 
    "WITH_UNLOCK_MISSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode.gui.game_control.story_mode_controller.GAMEMODE_DEFAULT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.game_control.story_mode_controller.GAMEMODE_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "needToShowUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "needToShowUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonusType", 
      "iconType", 
      "sortDirection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "rating"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider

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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider", 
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

### story_mode.gui.game_control.story_mode_controller.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### story_mode.gui.game_control.story_mode_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IItemsCache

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

### story_mode.gui.game_control.story_mode_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IItemsCache"
}

### story_mode.gui.game_control.story_mode_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IItemsCache", 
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

### story_mode.gui.game_control.story_mode_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IItemsCache", 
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

### story_mode.gui.game_control.story_mode_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IItemsCache"
}

### story_mode.gui.game_control.story_mode_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IItemsCache", 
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

### story_mode.gui.game_control.story_mode_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IItemsCache", 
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

### story_mode.gui.game_control.story_mode_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IItemsCache"
}

### story_mode.gui.game_control.story_mode_controller.ILobbyContext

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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext"
}

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext"
}

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ILobbyContext", 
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

### story_mode.gui.game_control.story_mode_controller.INFO_PAGE_STORY_MODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.game_control.story_mode_controller.INFO_PAGE_STORY_MODE_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore"
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore"
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore"
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore"
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore"
}

### story_mode.gui.game_control.story_mode_controller.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector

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

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector", 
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

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.getSessionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector", 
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

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector", 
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

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector", 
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

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.needCollectSessionData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector", 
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

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.needCollectSystemData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector", 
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

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.noteHangarLoadingState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector", 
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

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.noteLastArenaData

- Kind: method
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector", 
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

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector", 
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

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector", 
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

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector", 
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

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.update

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector"
}

### story_mode.gui.game_control.story_mode_controller.IStoryModeController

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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.IUILoggingCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ensureSession", 
    "fini", 
    "init", 
    "isFeatureEnabled", 
    "log", 
    "logImmediately", 
    "send", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.game_control.story_mode_controller.IUILoggingCore.ensureSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IUILoggingCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/ui_logging.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IUILoggingCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IUILoggingCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/ui_logging.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IUILoggingCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IUILoggingCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/ui_logging.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IUILoggingCore.isFeatureEnabled

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IUILoggingCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/ui_logging.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IUILoggingCore.log

- Kind: method
- Signature: (self, feature, group, action, loglevel, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IUILoggingCore", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "feature", 
      "group", 
      "action", 
      "loglevel"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/ui_logging.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode.gui.game_control.story_mode_controller.IUILoggingCore.logImmediately

- Kind: method
- Signature: (self, feature, group, action, loglevel, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IUILoggingCore", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "feature", 
      "group", 
      "action", 
      "loglevel"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/ui_logging.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode.gui.game_control.story_mode_controller.IUILoggingCore.send

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IUILoggingCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/ui_logging.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IUILoggingCore.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IUILoggingCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ensureSession"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/ui_logging.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.game_control.story_mode_controller.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

### story_mode.gui.game_control.story_mode_controller.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceLogin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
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
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.game_control.story_mode_controller.MissionId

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

### story_mode.gui.game_control.story_mode_controller.MissionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "bonusType", 
    "difficulty", 
    "disabledTimer", 
    "displayName", 
    "enabled", 
    "geometry", 
    "getBattlesToUnlock", 
    "getLockReason", 
    "getMissionReward", 
    "getSwitchVehicles", 
    "getTask", 
    "getTaskConditionValues", 
    "getTasksReward", 
    "getUnlockedTasks", 
    "hasOutroVideo", 
    "isEvent", 
    "missionId", 
    "missionLocker", 
    "missionType", 
    "newbieBattlesMax", 
    "newbieBattlesMin", 
    "reward", 
    "showRewardInBattleResults", 
    "sounds", 
    "spawnGroup", 
    "switchVehicles", 
    "tasks", 
    "unlockMission", 
    "vehicle"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.gui.game_control.story_mode_controller.MissionModel.getBattlesToUnlock

- Kind: method
- Signature: (self, battlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.MissionModel.getLockReason

- Kind: method
- Signature: (self, progress, battlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "progress", 
      "battlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.MissionModel.getMissionReward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forBattleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.MissionModel.getSwitchVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withDefaultVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.MissionModel.getTask

- Kind: method
- Signature: (self, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "taskId"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.MissionModel.getTaskConditionValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.MissionModel.getTasksReward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tasksIds", 
      "isBattlePassActive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.MissionModel.getUnlockedTasks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.MissionModel.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionModel"
}

### story_mode.gui.game_control.story_mode_controller.MissionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EVENT", 
    "ONBOARDING", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode.gui.game_control.story_mode_controller.MissionsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_eventMissions", 
    "_lastMissionId", 
    "_missionsById", 
    "_regularMissions", 
    "filter", 
    "getMission", 
    "isEvent", 
    "isEventEnabled", 
    "isOnboarding", 
    "missions", 
    "onboarding", 
    "onboardingLastMissionId"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.gui.game_control.story_mode_controller.MissionsModel.filter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionsModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enabled", 
      "missionType"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.MissionsModel.getMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.MissionsModel.isEvent

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.MissionsModel.isEventEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionsModel"
}

### story_mode.gui.game_control.story_mode_controller.MissionsModel.isOnboarding

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.MissionsModel.onboardingLastMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionsModel"
}

### story_mode.gui.game_control.story_mode_controller.OnceOnlyHints

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### story_mode.gui.game_control.story_mode_controller.OverrideData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_OverrideData__args", 
    "_OverrideData__kwargs", 
    "_OverrideData__loadParams", 
    "args", 
    "checkCondition", 
    "getFadeCtx", 
    "kwargs", 
    "loadParams", 
    "prepareAdditionalParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.game_control.story_mode_controller.OverrideData.args

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.OverrideData"
}

### story_mode.gui.game_control.story_mode_controller.OverrideData.checkCondition

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.OverrideData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/view_overrider.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.game_control.story_mode_controller.OverrideData.getFadeCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.OverrideData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/view_overrider.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.OverrideData.kwargs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.OverrideData"
}

### story_mode.gui.game_control.story_mode_controller.OverrideData.loadParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.OverrideData"
}

### story_mode.gui.game_control.story_mode_controller.OverrideData.prepareAdditionalParams

- Kind: method
- Signature: (self, params, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.OverrideData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/view_overrider.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.game_control.story_mode_controller.PLAYER_TEAM_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.game_control.story_mode_controller.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STORY_MODE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.game_control.story_mode_controller.PROGRESS_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.game_control.story_mode_controller.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.game_control.story_mode_controller.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### story_mode.gui.game_control.story_mode_controller.RequestResultsContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_RequestResultsContext__arenaBonusType", 
    "_RequestResultsContext__arenaUniqueID", 
    "_RequestResultsContext__resetCache", 
    "_RequestResultsContext__showIfPosted", 
    "_RequestResultsContext__showImmediately", 
    "getArenaBonusType", 
    "getArenaUniqueID", 
    "needToShowIfPosted", 
    "needToShowImmediately", 
    "resetCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.game_control.story_mode_controller.RequestResultsContext.getArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.RequestResultsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.RequestResultsContext.getArenaUniqueID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.RequestResultsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.RequestResultsContext.needToShowIfPosted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.RequestResultsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.RequestResultsContext.needToShowImmediately

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.RequestResultsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.RequestResultsContext.resetCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.RequestResultsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.SM_CONGRATULATIONS_MESSAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.game_control.story_mode_controller.SOUND_REMAPPING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.game_control.story_mode_controller.STORY_MODE_AB_FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.game_control.story_mode_controller.STORY_MODE_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 196, 
  "attribute_names": [
    "_ServerSettings__getGlobalSetting", 
    "_ServerSettings__updateABFeatureTestConfig", 
    "_ServerSettings__updateAdvancedAchievementsConfig", 
    "_ServerSettings__updateBattleMatters", 
    "_ServerSettings__updateBattleRoyale", 
    "_ServerSettings__updateBlueprints", 
    "_ServerSettings__updateBlueprintsConvertSaleConfig", 
    "_ServerSettings__updateClanProfile", 
    "_ServerSettings__updateCollectionsConfig", 
    "_ServerSettings__updateEULA", 
    "_ServerSettings__updateEasyTankEquipConfig", 
    "_ServerSettings__updateEpic", 
    "_ServerSettings__updateEventBattles", 
    "_ServerSettings__updateExchangeRates", 
    "_ServerSettings__updateGiftSystemConfig", 
    "_ServerSettings__updateIngameTournamentConfig", 
    "_ServerSettings__updateLimitedUIConfig", 
    "_ServerSettings__updateLiveOpsWebEventsConfig", 
    "_ServerSettings__updateLootBoxSystemConfig", 
    "_ServerSettings__updateLootBoxesTooltipConfig", 
    "_ServerSettings__updateMapbox", 
    "_ServerSettings__updatePeripheryRoutingConfig", 
    "_ServerSettings__updatePersonalReserves", 
    "_ServerSettings__updatePlayLimitsConfig", 
    "_ServerSettings__updatePreBattleHighlightsConfig", 
    "_ServerSettings__updatePreModerationConfig", 
    "_ServerSettings__updatePrestigeMilestonesConfig", 
    "_ServerSettings__updateProgressiveReward", 
    "_ServerSettings__updateRanked", 
    "_ServerSettings__updateReactiveCommunicationConfig", 
    "_ServerSettings__updateReferralProgramConfig", 
    "_ServerSettings__updateSeniorityAwards", 
    "_ServerSettings__updateShop", 
    "_ServerSettings__updateSquadBonus", 
    "_ServerSettings__updateSteamShadeConfig", 
    "_ServerSettings__updateTournamentsConfig", 
    "_ServerSettings__updateUILogging", 
    "_ServerSettings__updateUnitAssemblerConfig", 
    "_ServerSettings__updateVehiclePostProgressionConfig", 
    "_ServerSettings__updateW2GTConfig", 
    "_ServerSettings__updateWgcg", 
    "_ServerSettings__updateWgnp", 
    "_ServerSettings__updateWinbackConfig", 
    "abFeatureTestConfig", 
    "advancedAchievementsConfig", 
    "battleMattersConfig", 
    "battleRoyale", 
    "blueprintsConfig", 
    "bwHallOfFame", 
    "challengesConfig", 
    "clanProfile", 
    "clear", 
    "collectionsConfig", 
    "eSportCurrentSeason", 
    "elenUpdateInterval", 
    "epicBattles", 
    "epicMetaGame", 
    "eula", 
    "eventBattlesConfig", 
    "exchangeRates", 
    "fileServer", 
    "frontline", 
    "getAchievements20GeneralConfig", 
    "getActiveTestConfirmationConfig", 
    "getAdditionalBonusConfig", 
    "getBattlePassConfig", 
    "getBlueprintsConvertSaleConfig", 
    "getClansConfig", 
    "getConfigModel", 
    "getCrystalRewardConfig", 
    "getCustomizationQuestsConfig", 
    "getDailyQuestConfig", 
    "getDisabledPMOperations", 
    "getDisabledPersonalMissions", 
    "getDogTagsConfig", 
    "getEasyTankEquip", 
    "getHeroVehicles", 
    "getLootBoxConfig", 
    "getLootBoxSystemConfig", 
    "getLootBoxesTooltipConfig", 
    "getMagneticAutoAimConfig", 
    "getMarathonConfig", 
    "getMiscGUISettings", 
    "getOptionalDevicesUsageConfig", 
    "getPetSystemConfig", 
    "getPiggyBankConfig", 
    "getPreferredMapsConfig", 
    "getPremQuestsConfig", 
    "getPremiumCreditsBonus", 
    "getPremiumXPBonus", 
    "getProgressiveRewardConfig", 
    "getRandomBattleLevelsForDemonstrator", 
    "getRandomMapsForDemonstrator", 
    "getReactiveCommunicationConfig", 
    "getSeniorityAwardsConfig", 
    "getSettings", 
    "getSquadRestrictions", 
    "getTradeInConfig", 
    "giftSystemConfig", 
    "ingameTournamentConfig", 
    "isAnonymizerEnabled", 
    "isAutoSellCheckBoxEnabled", 
    "isBattleBoostersEnabled", 
    "isBattleNotifierEnabled", 
    "isBlueprintDataChangedInDiff", 
    "isChatEnabled", 
    "isCollectorVehicleEnabled", 
    "isCommandBattleEnabled", 
    "isCrewBooksPurchaseEnabled", 
    "isCrewBooksSaleEnabled", 
    "isCustomizationEnabled", 
    "isDogTagComponentUnlockingEnabled", 
    "isDogTagCustomizationScreenEnabled", 
    "isDogTagEnabled", 
    "isDogTagInBattleEnabled", 
    "isDogTagInPostBattleEnabled", 
    "isDogTagsBattleMarkerEnabled", 
    "isElenEnabled", 
    "isEpicBattleEnabled", 
    "isEpicRandomAchievementsEnabled", 
    "isEpicRandomEnabled", 
    "isEpicRandomMarkOfMasteryEnabled", 
    "isEpicRandomMarksOnGunEnabled", 
    "isFieldPostEnabled", 
    "isGlobalMapEnabled", 
    "isHangarGeneralChatEnabled", 
    "isHofEnabled", 
    "isJunkCrewConversionEnabled", 
    "isLeaguesEnabled", 
    "isLegacyModeSelectorEnabled", 
    "isLinkWithHoFEnabled", 
    "isLootBoxEnabled", 
    "isLootBoxesEnabled", 
    "isManualEnabled", 
    "isMapsTrainingEnabled", 
    "isMentoringLicenseEnabled", 
    "isNationChangeEnabled", 
    "isOffersEnabled", 
    "isPMBattleProgressEnabled", 
    "isPersonalMissionsEnabled", 
    "isPhysicsSoundEnabled", 
    "isPlayerSubscriptionsEnabled", 
    "isPlayerSubscriptionsEntrypointHidden", 
    "isPreferredMapsEnabled", 
    "isPremiumInPostBattleEnabled", 
    "isPromoLoggingEnabled", 
    "isReferralProgramEnabled", 
    "isSandboxEnabled", 
    "isSessionStatsEnabled", 
    "isShopDataChangedInDiff", 
    "isSkillComponentsEnabled", 
    "isStorageEnabled", 
    "isStrongholdsEnabled", 
    "isTankmanRestoreEnabled", 
    "isTelecomRentalsEnabled", 
    "isTournamentEnabled", 
    "isTrainingBattleEnabled", 
    "isTrophyDevicesEnabled", 
    "isVehicleComparingEnabled", 
    "isVehicleRestoreEnabled", 
    "isWTREnabled", 
    "limitedUIConfig", 
    "liveOpsWebEventsConfig", 
    "lootBoxesTooltipConfig", 
    "mapbox", 
    "pbhConfig", 
    "peripheryRoutingConfig", 
    "personalReservesConfig", 
    "playLimitsConfig", 
    "preModerationConfig", 
    "prestigeConfig", 
    "prestigeMilestonesConfig", 
    "productCatalog", 
    "rankedBattles", 
    "recertificationFormState", 
    "referralProgramConfig", 
    "regionals", 
    "rewardBookId", 
    "roaming", 
    "set", 
    "shop", 
    "spgRedesignFeatures", 
    "squadPremiumBonus", 
    "steamShadeConfig", 
    "stronghold", 
    "telecomConfig", 
    "tournament", 
    "uiLogging", 
    "unitAssemblerConfig", 
    "update", 
    "vehiclePostProgression", 
    "w2gtConfig", 
    "wgcg", 
    "wgnp", 
    "winbackConfig", 
    "xppToConvert"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__getGlobalSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsName", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateABFeatureTestConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateAdvancedAchievementsConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateBattleMatters

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateBattleRoyale

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3061, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateBlueprints

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3068, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateBlueprintsConvertSaleConfig

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateClanProfile

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateCollectionsConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateEULA

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3029, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateEasyTankEquipConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateEpic

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateEventBattles

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateExchangeRates

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateGiftSystemConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateIngameTournamentConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateLimitedUIConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateLiveOpsWebEventsConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateLootBoxSystemConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateLootBoxesTooltipConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateMapbox

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePeripheryRoutingConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePersonalReserves

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePlayLimitsConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePreBattleHighlightsConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePreModerationConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePrestigeMilestonesConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateProgressiveReward

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateRanked

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateReactiveCommunicationConfig

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateReferralProgramConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateSeniorityAwards

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3082, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateShop

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3058, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateSquadBonus

- Kind: method
- Signature: (self, sourceSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sourceSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateSteamShadeConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateTournamentsConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateUILogging

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateUnitAssemblerConfig

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateVehiclePostProgressionConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateW2GTConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateWgcg

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateWgnp

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateWinbackConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.abFeatureTestConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.advancedAchievementsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.battleMattersConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.battleRoyale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.blueprintsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.bwHallOfFame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.challengesConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.clanProfile

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.collectionsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.eSportCurrentSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.elenUpdateInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.epicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.epicMetaGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.eula

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.eventBattlesConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.exchangeRates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.fileServer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.frontline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getAchievements20GeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getActiveTestConfirmationConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getAdditionalBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getBattlePassConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getBlueprintsConvertSaleConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getClansConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2955, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getConfigModel

- Kind: method
- Signature: (self, schema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schema"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getCrystalRewardConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getCustomizationQuestsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getDailyQuestConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getDisabledPMOperations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getDisabledPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getDogTagsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getEasyTankEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getHeroVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getLootBoxConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getLootBoxSystemConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getLootBoxesTooltipConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2990, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getMagneticAutoAimConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getMarathonConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getMiscGUISettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getOptionalDevicesUsageConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getPetSystemConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getPiggyBankConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getPreferredMapsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getPremQuestsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getPremiumCreditsBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2901, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getPremiumXPBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getProgressiveRewardConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getRandomBattleLevelsForDemonstrator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getRandomMapsForDemonstrator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getReactiveCommunicationConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getSeniorityAwardsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getSquadRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getTradeInConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.giftSystemConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.ingameTournamentConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isAnonymizerEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isAutoSellCheckBoxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isBattleBoostersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isBattleNotifierEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isBlueprintDataChangedInDiff

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isChatEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isCollectorVehicleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isCommandBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isCrewBooksPurchaseEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isCrewBooksSaleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagComponentUnlockingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagCustomizationScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2765, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagInPostBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagsBattleMarkerEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isElenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicRandomAchievementsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2839, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicRandomEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2836, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicRandomMarkOfMasteryEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicRandomMarksOnGunEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isFieldPostEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isGlobalMapEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2910, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isHangarGeneralChatEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isHofEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isJunkCrewConversionEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isLeaguesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isLegacyModeSelectorEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isLinkWithHoFEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isLootBoxEnabled

- Kind: method
- Signature: (self, boxId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isLootBoxesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isManualEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isMapsTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isMentoringLicenseEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isNationChangeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isOffersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isPMBattleProgressEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isPersonalMissionsEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branchName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isPhysicsSoundEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isPlayerSubscriptionsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isPlayerSubscriptionsEntrypointHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isPreferredMapsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isPremiumInPostBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isPromoLoggingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isReferralProgramEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2892, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isSandboxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isSessionStatsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isShopDataChangedInDiff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "fieldName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isSkillComponentsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isStorageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isStrongholdsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isTankmanRestoreEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isTelecomRentalsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isTournamentEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isTrainingBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isTrophyDevicesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isVehicleComparingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isVehicleRestoreEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isWTREnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.limitedUIConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.liveOpsWebEventsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.mapbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.pbhConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.peripheryRoutingConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.personalReservesConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.playLimitsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.preModerationConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.prestigeConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.prestigeMilestonesConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.productCatalog

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.rankedBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.recertificationFormState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.referralProgramConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.regionals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.rewardBookId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.roaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.set

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.shop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.spgRedesignFeatures

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.squadPremiumBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.steamShadeConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.stronghold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.telecomConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.tournament

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.uiLogging

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.unitAssemblerConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.update

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.vehiclePostProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.w2gtConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.wgcg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.wgnp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

### story_mode.gui.game_control.story_mode_controller.ServerSettings.xppToConvert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.SettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "afk", 
    "enabled", 
    "entryPoint", 
    "eventName", 
    "hideGameLoadingTimeout", 
    "joinToQueueFromLogin", 
    "modeSelectorCardColumn", 
    "modeSelectorCardPriority", 
    "newbieAdvertisingEnabled", 
    "newbieBannerEnabled", 
    "parallaxEnabled", 
    "waitTimeQueue"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.gui.game_control.story_mode_controller.SoundsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SoundsController__startSound", 
    "_startAmbience", 
    "_startMusic", 
    "setStateIfProvided", 
    "startBattleMusic", 
    "startMusicAndAmbience", 
    "stopBattleMusic", 
    "stopMusicAndAmbience", 
    "stopSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.game_control.story_mode_controller.SoundsController._SoundsController__startSound

- Kind: method
- Signature: (self, currentSound, newSound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.SoundsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentSound", 
      "newSound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.SoundsController._startAmbience

- Kind: method
- Signature: (self, ambience)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.SoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ambience"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.SoundsController._startMusic

- Kind: method
- Signature: (self, music)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.SoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "music"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.SoundsController.setStateIfProvided

- Kind: method
- Signature: (group=, state=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.SoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "group", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.SoundsController.startBattleMusic

- Kind: method
- Signature: (self, soundSchema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.SoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundSchema"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.SoundsController.startMusicAndAmbience

- Kind: method
- Signature: (self, soundSchema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.SoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundSchema"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.SoundsController.stopBattleMusic

- Kind: method
- Signature: (self, soundSchema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.SoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundSchema"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.SoundsController.stopMusicAndAmbience

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.SoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.SoundsController.stopSound

- Kind: method
- Signature: (sound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.SoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "sound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 87, 
  "attribute_names": [
    "_StoryModeController__assignSelectedMission", 
    "_StoryModeController__chooseEventSelectedMissionIds", 
    "_StoryModeController__chooseLastUnlockedMissionIds", 
    "_StoryModeController__chooseNewbieSelectedMissionIds", 
    "_StoryModeController__chooseSelectedMissionsIds", 
    "_StoryModeController__clear", 
    "_StoryModeController__closeExcessiveWindows", 
    "_StoryModeController__configModelUpdateHandler", 
    "_StoryModeController__getMissionsByBattleCount", 
    "_StoryModeController__getMissionsWithUnlockMission", 
    "_StoryModeController__getNotCompletedMissions", 
    "_StoryModeController__handleChatMessage", 
    "_StoryModeController__onAccountComponentsSynced", 
    "_StoryModeController__onAvatarBecomeNonPlayer", 
    "_StoryModeController__onClientUpdated", 
    "_StoryModeController__onEnterPrb", 
    "_StoryModeController__onExitPrb", 
    "_StoryModeController__onLobbyAppInitialized", 
    "_StoryModeController__onPrbDispatcherCreated", 
    "_StoryModeController__onSelectVehicleInHangar", 
    "_StoryModeController__progress", 
    "_StoryModeController__requestBattleResults", 
    "_StoryModeController__showBattleResults", 
    "_StoryModeController__unsuccessfulSwitchHandler", 
    "_appLoader", 
    "_battleResults", 
    "_clientSettings", 
    "_isMissionDisabledByABGroup", 
    "_itemsCache", 
    "_lobbyContext", 
    "_selectRandomMode", 
    "_serverSettings", 
    "_sessionProvider", 
    "_settingsCore", 
    "_statsCollector", 
    "_uiLoggerCore", 
    "_webController", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "fini", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "init", 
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
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onKickedFromQueue", 
    "onLobbyInited", 
    "onOutroVideoComplete", 
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "prbDispatcher", 
    "prbEntity", 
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
    "story_mode.skeletons.story_mode_controller.IStoryModeController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__assignSelectedMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__chooseEventSelectedMissionIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__chooseLastUnlockedMissionIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__chooseNewbieSelectedMissionIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__chooseSelectedMissionsIds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "missionType", 
      "precondition", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "regular", 
      "<default:__builtin__.function>", 
      "<default:__builtin__.function>"
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__closeExcessiveWindows

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 656, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__configModelUpdateHandler

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__getMissionsByBattleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__getMissionsWithUnlockMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__getNotCompletedMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__handleChatMessage

- Kind: method
- Signature: (self, _, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onAccountComponentsSynced

- Kind: method
- Signature: (self, ctx, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onAvatarBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onClientUpdated

- Kind: method
- Signature: (self, diff, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onEnterPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onExitPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onLobbyAppInitialized

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onPrbDispatcherCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onSelectVehicleInHangar

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__requestBattleResults

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__showBattleResults

- Kind: method
- Signature: (self, lastArenaUniqueId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lastArenaUniqueId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__unsuccessfulSwitchHandler

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.StoryModeController._clientSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._isMissionDisabledByABGroup

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController._selectRandomMode

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.StoryModeController._serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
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
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.exitQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionType"
    ], 
    "code_flags": 16483, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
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
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.goToQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "missionId", 
      "taskId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.onKickedFromQueue

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.StoryModeController.onLobbyInited

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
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
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController"
}

### story_mode.gui.game_control.story_mode_controller.StoryModeController.switchPrb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeController", 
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

### story_mode.gui.game_control.story_mode_controller.StoryModeNameFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "gui.battle_control.arena_info.player_format.PlayerFullNameFormatter"
  ]
}

### story_mode.gui.game_control.story_mode_controller.StoryModeNameFormatter.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeNameFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vInfoVO", 
      "playerName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/arena_info/player_format.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.StoryModeOverrideData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_storyModeCtrl", 
    "checkCondition"
  ], 
  "bases": [
    "gui.Scaleform.framework.view_overrider.OverrideData"
  ]
}

### story_mode.gui.game_control.story_mode_controller.StoryModeOverrideData.checkCondition

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeOverrideData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.game_control.story_mode_controller.UseStoryModeFading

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

### story_mode.gui.game_control.story_mode_controller.VIEW_ALIAS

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

### story_mode.gui.game_control.story_mode_controller.WindowLayer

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

### story_mode.gui.game_control.story_mode_controller._logger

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

### story_mode.gui.game_control.story_mode_controller.adisp_process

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

### story_mode.gui.game_control.story_mode_controller.eventEntryPointValidator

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
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.g_playerEvents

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

### story_mode.gui.game_control.story_mode_controller.getClientSettings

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
    "filename": "story_mode/scripts/client/story_mode/configs/sm_client_settings.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.getLogger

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

### story_mode.gui.game_control.story_mode_controller.getMissionNewSeenId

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
    "filename": "story_mode/scripts/client/story_mode/account_settings.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.isMissionCompleted

- Kind: function
- Signature: (progress, missionModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "progress", 
      "missionModel"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/helpers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.isMissionDisabledByABGroup

- Kind: function
- Signature: (mission, group, abConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "mission", 
      "group", 
      "abConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/helpers.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.isNewbieAdvertisingScreenSeen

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
    "filename": "story_mode/scripts/client/story_mode/account_settings.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.isPlayerAccount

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.isPlayerAvatar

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.isTaskCompleted

- Kind: function
- Signature: (progress, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "progress", 
      "missionId", 
      "taskId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/helpers.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.newbieEntryPointValidator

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
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.py", 
    "first_line": 799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### story_mode.gui.game_control.story_mode_controller.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### story_mode.gui.game_control.story_mode_controller.setMissionNewSeenId

- Kind: function
- Signature: (missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/account_settings.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.showNewbieAdvertisingWindow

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

### story_mode.gui.game_control.story_mode_controller.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "diff", 
      "cache", 
      "parentKey", 
      "changeList", 
      "defaultCacheType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client_common/shared_utils/account_helpers/diff_utils.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_controller.viewitems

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
    "first_line": 272, 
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

- story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger.initialize (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger.log (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.EventMissionSelector — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.EventMissionSelector — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.attachCursor (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.changeSpace (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.createBattle (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.createLobby (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.destroyBattle (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.destroyLobby (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.detachCursor (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.fini (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.getApp (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.getAppStateID (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.getDefBattleApp (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.getSpaceID (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.getWaitingWorker (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.handleKey (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.init (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.showLobby (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.switchAccountEntity (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IAppLoader.syncCursor (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.clear (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.fini (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getResultsVO (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.init (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.postResult (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.requestEmblem (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.requestResults (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.start (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IItemsCache — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IItemsCache.fini (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IItemsCache — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IItemsCache.init (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IItemsCache — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IItemsCache — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IItemsCache.update (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IItemsCache — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IItemsCache — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IItemsCache.items (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IItemsCache — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IItemsCache.waitForSync (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.clear (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.update (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ISettingsCore.applySetting (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ISettingsCore.applySettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ISettingsCore.clear (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ISettingsCore.fini (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ISettingsCore.getSetting (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ISettingsCore.init (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ISettingsCore.packSettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ISettingsCore.isReady (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ISettingsCore.options (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ISettingsCore.storages (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.fini (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.getSessionData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.getStatistics (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.init (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.reset (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.start (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.stop (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.update (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IUILoggingCore.ensureSession (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IUILoggingCore.fini (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IUILoggingCore.init (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IUILoggingCore.isFeatureEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IUILoggingCore.log (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IUILoggingCore.logImmediately (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IUILoggingCore.send (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IUILoggingCore.start (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.addListener (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.changeState (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.fini (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.getAccountProfile (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.getClanCommonData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.getClanDbID (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.getClanDossier (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.getLimits (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.getStateID (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.getWebRequester (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.init (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.invalidate (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.isAvailable (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.isEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.isLoggedOn (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.login (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.onStateUpdated (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.removeListener (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.requestUsers (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.resyncLogin (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.sendRequest (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.start (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.stop (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.IWebController.isStarted (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.MissionId — INHERITS → enum.IntEnum (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.MissionModel — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.MissionModel.getBattlesToUnlock (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionModel — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.MissionModel.getLockReason (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionModel — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.MissionModel.getMissionReward (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionModel — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.MissionModel.getSwitchVehicles (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionModel — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.MissionModel.getTask (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionModel — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.MissionModel.getTaskConditionValues (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionModel — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.MissionModel.getTasksReward (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionModel — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.MissionModel.getUnlockedTasks (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionModel — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.MissionModel.isEvent (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.MissionModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.MissionType — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.MissionType — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.MissionsModel — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.MissionsModel.filter (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionsModel — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.MissionsModel.getMission (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionsModel — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.MissionsModel.isEvent (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionsModel — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.MissionsModel.isOnboarding (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionsModel — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.MissionsModel.isEventEnabled (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.MissionsModel — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.MissionsModel.onboardingLastMissionId (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.MissionsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.OnceOnlyHints — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.OverrideData — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.OverrideData.checkCondition (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.OverrideData — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.OverrideData.getFadeCtx (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.OverrideData — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.OverrideData.prepareAdditionalParams (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.OverrideData — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.OverrideData.args (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.OverrideData — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.OverrideData.kwargs (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.OverrideData — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.OverrideData.loadParams (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.OverrideData — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.PLAYER_TEAM_RESULT — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.RequestResultsContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.RequestResultsContext.getArenaBonusType (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.RequestResultsContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.RequestResultsContext.getArenaUniqueID (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.RequestResultsContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.RequestResultsContext.needToShowIfPosted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.RequestResultsContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.RequestResultsContext.needToShowImmediately (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.RequestResultsContext — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.RequestResultsContext.resetCache (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.RequestResultsContext — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__getGlobalSetting (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateABFeatureTestConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateAdvancedAchievementsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateBattleMatters (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateBattleRoyale (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateBlueprints (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateBlueprintsConvertSaleConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateClanProfile (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateCollectionsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateEULA (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateEasyTankEquipConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateEpic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateEventBattles (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateExchangeRates (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateGiftSystemConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateIngameTournamentConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateLimitedUIConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateLiveOpsWebEventsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateLootBoxSystemConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateLootBoxesTooltipConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateMapbox (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePeripheryRoutingConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePersonalReserves (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePlayLimitsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePreBattleHighlightsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePreModerationConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePrestigeMilestonesConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateProgressiveReward (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateRanked (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateReactiveCommunicationConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateReferralProgramConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateSeniorityAwards (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateShop (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateSquadBonus (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateSteamShadeConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateTournamentsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateUILogging (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateUnitAssemblerConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateVehiclePostProgressionConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateW2GTConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateWgcg (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateWgnp (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateWinbackConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.clear (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.elenUpdateInterval (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getAchievements20GeneralConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getActiveTestConfirmationConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getAdditionalBonusConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getBattlePassConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getBlueprintsConvertSaleConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getClansConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getConfigModel (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getCrystalRewardConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getCustomizationQuestsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getDailyQuestConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getDisabledPMOperations (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getDisabledPersonalMissions (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getDogTagsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getEasyTankEquip (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getHeroVehicles (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getLootBoxConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getLootBoxSystemConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getLootBoxesTooltipConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getMagneticAutoAimConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getMarathonConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getMiscGUISettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getOptionalDevicesUsageConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getPetSystemConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getPiggyBankConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getPreferredMapsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getPremQuestsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getPremiumCreditsBonus (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getPremiumXPBonus (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getProgressiveRewardConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getRandomBattleLevelsForDemonstrator (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getRandomMapsForDemonstrator (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getReactiveCommunicationConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getSeniorityAwardsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getSettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getSquadRestrictions (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.getTradeInConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isAnonymizerEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isAutoSellCheckBoxEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isBattleBoostersEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isBattleNotifierEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isBlueprintDataChangedInDiff (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isChatEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isCollectorVehicleEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isCommandBattleEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isCrewBooksPurchaseEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isCrewBooksSaleEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isCustomizationEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagComponentUnlockingEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagCustomizationScreenEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagInBattleEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagInPostBattleEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagsBattleMarkerEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isElenEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicBattleEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicRandomAchievementsEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicRandomEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicRandomMarkOfMasteryEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicRandomMarksOnGunEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isFieldPostEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isGlobalMapEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isHangarGeneralChatEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isHofEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isJunkCrewConversionEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isLeaguesEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isLegacyModeSelectorEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isLinkWithHoFEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isLootBoxEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isLootBoxesEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isManualEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isMapsTrainingEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isMentoringLicenseEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isNationChangeEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isOffersEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isPMBattleProgressEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isPersonalMissionsEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isPhysicsSoundEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isPlayerSubscriptionsEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isPlayerSubscriptionsEntrypointHidden (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isPreferredMapsEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isPremiumInPostBattleEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isPromoLoggingEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isReferralProgramEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isSandboxEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isSessionStatsEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isShopDataChangedInDiff (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isSkillComponentsEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isStorageEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isStrongholdsEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isTankmanRestoreEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isTelecomRentalsEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isTournamentEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isTrainingBattleEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isTrophyDevicesEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isVehicleComparingEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isVehicleRestoreEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.isWTREnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.recertificationFormState (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.rewardBookId (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.set (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.update (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.ServerSettings.xppToConvert (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.abFeatureTestConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.advancedAchievementsConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.battleMattersConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.battleRoyale (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.blueprintsConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.bwHallOfFame (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.challengesConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.clanProfile (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.collectionsConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.eSportCurrentSeason (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.epicBattles (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.epicMetaGame (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.eula (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.eventBattlesConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.exchangeRates (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.fileServer (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.frontline (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.giftSystemConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.ingameTournamentConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.limitedUIConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.liveOpsWebEventsConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.lootBoxesTooltipConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.mapbox (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.pbhConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.peripheryRoutingConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.personalReservesConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.playLimitsConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.preModerationConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.prestigeConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.prestigeMilestonesConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.productCatalog (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.rankedBattles (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.referralProgramConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.regionals (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.roaming (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.shop (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.spgRedesignFeatures (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.squadPremiumBonus (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.steamShadeConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.stronghold (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.telecomConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.tournament (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.uiLogging (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.unitAssemblerConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.vehiclePostProgression (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.w2gtConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.wgcg (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.wgnp (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.ServerSettings.winbackConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.SettingsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.SoundsController._SoundsController__startSound (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.SoundsController._startAmbience (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.SoundsController._startMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.SoundsController.setStateIfProvided (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.SoundsController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.SoundsController.startMusicAndAmbience (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.SoundsController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.SoundsController.stopMusicAndAmbience (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SoundsController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.SoundsController.stopSound (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SoundsController — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__assignSelectedMission (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__chooseEventSelectedMissionIds (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__chooseLastUnlockedMissionIds (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__chooseNewbieSelectedMissionIds (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__chooseSelectedMissionsIds (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__clear (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__closeExcessiveWindows (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__configModelUpdateHandler (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__getMissionsByBattleCount (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__getMissionsWithUnlockMission (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__getNotCompletedMissions (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__handleChatMessage (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onAccountComponentsSynced (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onAvatarBecomeNonPlayer (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onClientUpdated (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onEnterPrb (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onExitPrb (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onLobbyAppInitialized (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onPrbDispatcherCreated (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onSelectVehicleInHangar (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__requestBattleResults (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__showBattleResults (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__unsuccessfulSwitchHandler (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._isMissionDisabledByABGroup (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController._selectRandomMode (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.fini (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.init (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.onAvatarBecomePlayer (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.onDisconnected (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.onKickedFromQueue (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.onLobbyInited (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.onPrbEntitySwitched (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.onPrbEntitySwitching (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__progress (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.StoryModeController._clientSettings (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.StoryModeController._serverSettings (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.StoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.StoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.StoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.StoryModeController.missions (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.StoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.StoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.StoryModeController.prbDispatcher (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.StoryModeController.prbEntity (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.StoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.StoryModeController.settings (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_controller.StoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.StoryModeController — INHERITS → story_mode.skeletons.story_mode_controller.IStoryModeController (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.StoryModeNameFormatter — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeNameFormatter.format (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeNameFormatter — INHERITS → gui.battle_control.arena_info.player_format.PlayerFullNameFormatter (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.StoryModeOverrideData — DECLARES_METHOD → story_mode.gui.game_control.story_mode_controller.StoryModeOverrideData.checkCondition (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeOverrideData — INHERITS → gui.Scaleform.framework.view_overrider.OverrideData (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.UseStoryModeFading — INHERITS → gui.impl.common.fade_manager.UseFading (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- story_mode.gui.game_control.story_mode_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- story_mode.gui.game_control.story_mode_controller — IMPORTS → AccountCommands (Runtime module namespace reference)
- story_mode.gui.game_control.story_mode_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- story_mode.gui.game_control.story_mode_controller — IMPORTS → Event (Runtime module namespace reference)
- story_mode.gui.game_control.story_mode_controller — IMPORTS → WWISE (Runtime module namespace reference)
- story_mode.gui.game_control.story_mode_controller — IMPORTS → account_helpers.AccountSyncData (Runtime module namespace reference)
- story_mode.gui.game_control.story_mode_controller — IMPORTS → gui.app_loader (Runtime module namespace reference)
- story_mode.gui.game_control.story_mode_controller — IMPORTS → gui.shared.events (Runtime module namespace reference)
- story_mode.gui.game_control.story_mode_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- story_mode.gui.game_control.story_mode_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:01Z | runtime_introspection | Read-only REPL inventory: 606 symbols and 595 relationships.
