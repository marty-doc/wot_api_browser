# gui.server_events.battle_royale_formatters runtime API

- Module: gui.server_events.battle_royale_formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:49Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### gui.server_events.battle_royale_formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BATTLE_ROYALE", 
    "BRSections", 
    "ILobbyContext", 
    "IngameBattleRoyaleResultsViewDataFormatter", 
    "SOLO_ITEMS_ORDER", 
    "SQUAD_ITEMS_ORDER", 
    "StatsItemType", 
    "_ETYPE", 
    "_logger", 
    "dependency", 
    "logging", 
    "vos_collections"
  ]
}

### gui.server_events.battle_royale_formatters.ARENA_BONUS_TYPE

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

### gui.server_events.battle_royale_formatters.BATTLE_ROYALE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 308, 
  "attribute_names": [
    "ALERTMESSAGE_CEASEFIREALLSERVERS", 
    "ALERTMESSAGE_CEASEFIRECURRENTSERVER", 
    "ALERTMESSAGE_CHANGESERVERBUTTON", 
    "ALERTMESSAGE_MODEISFINISHED", 
    "ALERTMESSAGE_MODEISUNAVAILABLE", 
    "BANNER_INFO_DISABLED", 
    "BANNER_INFO_SEASONACTIVE", 
    "BANNER_SEASONDATE_SEASONLASTS", 
    "BANNER_SUBTITLE", 
    "BANNER_TIMELEFT_HOUR", 
    "BANNER_TIMELEFT_HOURS", 
    "BANNER_TIMELEFT_MINUTES", 
    "BANNER_TIMER_LESSONEMIN", 
    "BANNER_TITLE", 
    "BATTLERESULT_BATTLEPASSWIDGET_CHAPTERNOTCHOSEN", 
    "BATTLERESULT_BATTLEPASSWIDGET_PROGRESSIONCOMPLETED", 
    "BATTLERESULT_BATTLEPASSWIDGET_SUBMIT", 
    "BATTLERESULT_BATTLEPASSWIDGET_TITLE", 
    "BATTLERESULT_BATTLEPASSWIDGET_TOOLTIPS_CHAPTERNOTCHOSEN", 
    "BATTLERESULT_BATTLEPASSWIDGET_TOOLTIPS_INPROGRESS", 
    "BATTLERESULT_BATTLEPASSWIDGET_TOOLTIPS_PROGRESSIONCOMPLETED", 
    "BATTLERESULT_BATTLEQUESTSWIDGET_QUESTSCOMPLETE", 
    "BATTLERESULT_BATTLEQUESTSWIDGET_TITLE", 
    "BATTLERESULT_BATTLEREWARD_TITLE", 
    "BATTLERESULT_BUTTON_HANGAR", 
    "BATTLERESULT_INBATTLE_REWARDWARNING", 
    "BATTLERESULT_INBATTLE_SKIPANIM_ESC", 
    "BATTLERESULT_INBATTLE_SKIPANIM_TEXT", 
    "BATTLERESULT_PLAYERBATTLETYPESTATUS_BUTTON_TEXT", 
    "BATTLERESULT_PLAYERBATTLETYPESTATUS_CLAN", 
    "BATTLERESULT_PLAYERBATTLETYPESTATUS_HEADER_PLATOON", 
    "BATTLERESULT_PLAYERBATTLETYPESTATUS_HEADER_RANDOMPLATOON", 
    "BATTLERESULT_PLAYERBATTLETYPESTATUS_HEADER_SOLO", 
    "BATTLERESULT_PLAYERBATTLETYPESTATUS_TEXT_SOLO", 
    "BATTLERESULT_PREMIUMREWARDS_TITLE", 
    "BATTLERESULT_PREMIUMREWARDS_TOOLTIP", 
    "BATTLERESULT_PROGRESSSTAGE", 
    "BATTLERESULT_STATS_ANONYMIZER_BODY", 
    "BATTLERESULT_STATS_ANONYMIZER_ENEMY_HEADER", 
    "BATTLERESULT_STATS_ANONYMIZER_HEADER", 
    "BATTLERESULT_STATS_BODY_DAMAGEBLOCKEDBYARMOR", 
    "BATTLERESULT_STATS_BODY_DAMAGEDEALT", 
    "BATTLERESULT_STATS_BODY_KILLS", 
    "BATTLERESULT_STATS_BODY_PLACE", 
    "BATTLERESULT_STATS_BODY_SQUADKILLS", 
    "BATTLERESULT_STATS_HEADER_DAMAGEBLOCKEDBYARMOR", 
    "BATTLERESULT_STATS_HEADER_DAMAGEDEALT", 
    "BATTLERESULT_STATS_HEADER_KILLS", 
    "BATTLERESULT_STATS_HEADER_PLACE", 
    "BATTLERESULT_STATS_HEADER_SQUADKILLS", 
    "BATTLERESULT_STATS_TITLE_DAMAGEBLOCKEDBYARMOR", 
    "BATTLERESULT_STATS_TITLE_DAMAGEDEALT", 
    "BATTLERESULT_STATS_TITLE_KILLS", 
    "BATTLERESULT_STATS_TITLE_PLACE", 
    "BATTLERESULT_STATS_TITLE_SQUADKILLS", 
    "BATTLERESULT_TAB_LEADERBOARD", 
    "BATTLERESULT_TAB_RESULT", 
    "BATTLERESULT_TITLE_SQUADDESTROYED", 
    "BATTLERESULT_TITLE_VEHICLEDESTROYED", 
    "BATTLERESULT_TITLE_VICTORYFIRST", 
    "BATTLERESULT_TITLE_VICTORYOTHER", 
    "BATTLEROYALECAROUSEL_LOCKEDTOOLTIP_BODY", 
    "BATTLEROYALECAROUSEL_LOCKEDTOOLTIP_HEADER", 
    "BATTLE_RESPAWNMESSAGEPANEL_RESPAWNACTIVATEDSQUAD_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_RESPAWNACTIVATED_DESCRIPTION", 
    "BATTLE_RESPAWNMESSAGEPANEL_RESPAWNACTIVATED_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_RESPAWNED_DESCRIPTION", 
    "BATTLE_RESPAWNMESSAGEPANEL_RESPAWNED_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_RESPAWNNOTAVAILABLESOON_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_RESPAWNNOTAVAILABLE_DESCRIPTION", 
    "BATTLE_RESPAWNMESSAGEPANEL_RESPAWNNOTAVAILABLE_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_RETURNTOBATTLE_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_INBATTLE_DESCRIPTION", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_INBATTLE_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_PICKUP_DESCRIPTION", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_PICKUP_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_RESPAWNING_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_SQUADMANRESPAWNED_DESCRIPTION", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_SQUADMANRESPAWNED_TITLE", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_STAYINCOVER_DESCRIPTION", 
    "BATTLE_RESPAWNMESSAGEPANEL_SQUAD_STAYINCOVER_TITLE", 
    "BATTLE_WINNERCONGRATULATIONSVIEW_BONUSACTIVATED", 
    "BATTLE_WINNERCONGRATULATIONSVIEW_BONUSFORFIRSTPLACE", 
    "BATTLE_WINNERCONGRATULATIONSVIEW_COLECTED", 
    "BATTLE_WINNERCONGRATULATIONSVIEW_TITLE", 
    "BUTTON_MODULES", 
    "BUTTON_REPAIR", 
    "CEASEFIRE_HEADER_CEASEFIREALLSERVERS", 
    "CEASEFIRE_HEADER_CEASEFIRECURRENTSERVER", 
    "CEASEFIRE_HEADER_MODEISUNAVAILABLE", 
    "CEASEFIRE_HEADER_SCHEDULE", 
    "CEASEFIRE_TEMPLATE_SCHEDULE", 
    "CEASEFIRE_TEXT_CEASEFIREALLSERVERS", 
    "CEASEFIRE_TEXT_CEASEFIRECURRENTSERVER", 
    "CEASEFIRE_TEXT_MODEISUNAVAILABLE", 
    "COMMANDERINFO_COMMONRANK", 
    "COMMANDERINFO_DESCRIPTION_CHINA", 
    "COMMANDERINFO_DESCRIPTION_FRANCE", 
    "COMMANDERINFO_DESCRIPTION_GERMANY", 
    "COMMANDERINFO_DESCRIPTION_POLAND", 
    "COMMANDERINFO_DESCRIPTION_SWEDEN", 
    "COMMANDERINFO_DESCRIPTION_UK", 
    "COMMANDERINFO_DESCRIPTION_USA", 
    "COMMANDERINFO_DESCRIPTION_USSR", 
    "COMMANDERINFO_FULLNAME_CHINA", 
    "COMMANDERINFO_FULLNAME_FRANCE", 
    "COMMANDERINFO_FULLNAME_GERMANY", 
    "COMMANDERINFO_FULLNAME_POLAND", 
    "COMMANDERINFO_FULLNAME_SWEDEN", 
    "COMMANDERINFO_FULLNAME_UK", 
    "COMMANDERINFO_FULLNAME_USA", 
    "COMMANDERINFO_FULLNAME_USSR", 
    "COMMANDERTOOLTIP_SPECIALTY_SKILLS", 
    "COMMANDERTOOLTIP_VEHICLEDESCRIPTION", 
    "FRAGPANEL_SQUADSCOUNT", 
    "HANGARRESULTS_BTNS_SCORE", 
    "HANGARRESULTS_BTNS_SUMMARY", 
    "HANGARVEHICLEINFO_CLOSEBTN", 
    "HANGARVEHICLEINFO_MODULETREETIP", 
    "HANGARVEHICLEINFO_TOOLTIPS_BATTLEPROGRESSION_NOTE", 
    "HANGARVEHICLEINFO_TOOLTIPS_BATTLEPROGRESSION_NOTEHIGHLIGHT1", 
    "HANGARVEHICLEINFO_TOOLTIPS_BATTLEPROGRESSION_NOTEHIGHLIGHT2", 
    "HANGARVEHICLEINFO_TOOLTIPS_BATTLEPROGRESSION_TITLE", 
    "HANGARVEHICLEINFO_TOOLTIPS_BATTLEPROGRESSION_TITLEDESCR", 
    "HANGARVEHICLEINFO_TOOLTIPS_BATTLEPROGRESSION_TUTORIAL", 
    "HANGARVEHICLEINFO_TOOLTIPS_BATTLEPROGRESSION_TUTORIALHIGHLIGHT", 
    "HANGARVEHICLEINFO_TUTORIALTEXT", 
    "LEVELUP_SEVERALTITLES", 
    "LEVELUP_TITLE", 
    "LEVELUP_TWOTITLES", 
    "LEVEL_UP_MAX_LEVEL_INFO_DESCRIPTION", 
    "LEVEL_UP_MAX_LEVEL_INFO_TITLE", 
    "MODESELECTOR_CYCLEISCOMING", 
    "MODESELECTOR_CYCLENOTSTARTED", 
    "PLAYERSPANEL_TITLE", 
    "PLAYERSTATS_DAMAGEBLOCKEDBYARMORSTAT_NAME", 
    "PLAYERSTATS_DAMAGEDEALTSTAT_NAME", 
    "PLAYERSTATS_KILLSSTAT_NAME", 
    "PLAYERSTATS_KILLSSTAT_SQUAD_NAME", 
    "PLAYERSTATS_PLACESTAT_NAME", 
    "PLAYERSTATS_TITLE", 
    "PLAYER_ERRORS_RADARINCOOLDOWN", 
    "PLAYER_ERRORS_VEHICLEISNOTDAMAGED", 
    "PLAYER_MESSAGES_CH00_CLINGEBOT_SH_DESTROYED", 
    "PLAYER_MESSAGES_DEATH_BY_BOT_ENEMY_ALLY", 
    "PLAYER_MESSAGES_DEATH_BY_BOT_ENEMY_ENEMY", 
    "PLAYER_MESSAGES_G00_BOMBER_SH_DESTROYED", 
    "PLAYER_MESSAGES_MINEFIELD_DESTROYED", 
    "PLAYER_MESSAGES_MINEFIELD_INSTALLED", 
    "PLAYER_MESSAGES_MODULETYPE_HULL", 
    "PLAYER_MESSAGES_MODULETYPE_VEHICLECHASSIS", 
    "PLAYER_MESSAGES_MODULETYPE_VEHICLEENGINE", 
    "PLAYER_MESSAGES_MODULETYPE_VEHICLEGUN", 
    "PLAYER_MESSAGES_MODULETYPE_VEHICLERADIO", 
    "PLAYER_MESSAGES_MODULETYPE_VEHICLETURRET", 
    "PLAYER_MESSAGES_RADAR_IS_READY_TO_USE", 
    "PLAYER_MESSAGES_VEHICLE_LEVEL_MAXED", 
    "PLAYER_MESSAGES_VEHICLE_LEVEL_UP", 
    "PLAYER_MESSAGES_VEHICLE_UPGRADE", 
    "POSTMORTEMPANEL_FIRSTTIP_BODY", 
    "POSTMORTEMPANEL_FIRSTTIP_TITLE", 
    "POSTMORTEMPANEL_SECONDTIP_BODY", 
    "POSTMORTEMPANEL_SECONDTIP_TITLE", 
    "PREBATTLE_BUTTONTITLE", 
    "PREBATTLE_DROPDOWNTITLE", 
    "PREBATTLE_LISTTITLE", 
    "PREBATTLE_MAPARZAGIR", 
    "PREBATTLE_MAPDREAMLAND", 
    "PREBATTLE_MAPRANDOM", 
    "PREBATTLE_TEAMFOOTERTITLE", 
    "PREBATTLE_TITLE", 
    "PREBATTLE_USERFOOTERTITLE", 
    "PREBATTLE_USERNOTREADY", 
    "PREBATTLE_USERREADY", 
    "PRIMETIME_STATUS_CYCLEFINISHEDONTHISSERVER", 
    "PRIMETIME_TOOLTIP_ENDOFCYCLEONTHISSERVER", 
    "PROXYPANEL_BUTTON", 
    "PROXYPANEL_LABEL", 
    "PROXYPANEL_STORE", 
    "QUESTSTOOLTIP_TIMELEFT", 
    "RADAR_HINT_NOBINDING", 
    "RADAR_HINT_PRESS", 
    "RADAR_HINT_TEXT", 
    "SEASON_202206_NAME", 
  

### gui.server_events.battle_royale_formatters.BRSections

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACHIEVEMENTS", 
    "BATTLE_PASS", 
    "BONUSES", 
    "BR_AWARD_TOKENS", 
    "COMMON", 
    "FINANCE", 
    "FINANCE_PREM", 
    "FINISH_REASON", 
    "IN_BATTLE", 
    "LEADERBOARD", 
    "PERSONAL", 
    "PROGRESS", 
    "REWARDS", 
    "STATS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.battle_royale_formatters.ILobbyContext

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

### gui.server_events.battle_royale_formatters.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

### gui.server_events.battle_royale_formatters.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext"
}

### gui.server_events.battle_royale_formatters.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.ILobbyContext", 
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

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_IngameBattleRoyaleResultsViewDataFormatter__createStatItem", 
    "_IngameBattleRoyaleResultsViewDataFormatter__getBlockedDamage", 
    "_IngameBattleRoyaleResultsViewDataFormatter__getDamageDealt", 
    "_IngameBattleRoyaleResultsViewDataFormatter__getKilled", 
    "_IngameBattleRoyaleResultsViewDataFormatter__getPlace", 
    "_IngameBattleRoyaleResultsViewDataFormatter__lobbyContext", 
    "_IngameBattleRoyaleResultsViewDataFormatter__maxPlaceValue", 
    "getSummaryStats", 
    "isInSquad", 
    "playersCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__createStatItem

- Kind: method
- Signature: (value, descr, imgID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "descr", 
      "imgID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/battle_royale_formatters.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__getBlockedDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/battle_royale_formatters.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__getDamageDealt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/battle_royale_formatters.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__getKilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/battle_royale_formatters.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__getPlace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/battle_royale_formatters.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__maxPlaceValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/battle_royale_formatters.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter.getSummaryStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/battle_royale_formatters.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter.isInSquad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter"
}

### gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter.playersCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter"
}

### gui.server_events.battle_royale_formatters.StatsItemType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DAMAGE_BLOCK", 
    "DAMAGE_DEAL", 
    "KILLS_SOLO", 
    "KILLS_SQUAD", 
    "PLACE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.battle_royale_formatters._ETYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ASSIST_DAMAGE", 
    "BLOCKED_DAMAGE", 
    "DAMAGE", 
    "RECEIVED_CRITICAL_HITS", 
    "RECEIVED_DAMAGE", 
    "STUN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.server_events.battle_royale_formatters._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.server_events.battle_royale_formatters.BATTLE_ROYALE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.battle_royale_formatters.BRSections — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.clear (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.update (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_METHOD → gui.server_events.battle_royale_formatters.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_PROPERTY → gui.server_events.battle_royale_formatters.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.server_events.battle_royale_formatters.ILobbyContext — DECLARES_PROPERTY → gui.server_events.battle_royale_formatters.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.server_events.battle_royale_formatters.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter — DECLARES_METHOD → gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__createStatItem (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter — DECLARES_METHOD → gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__getBlockedDamage (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter — DECLARES_METHOD → gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__getDamageDealt (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter — DECLARES_METHOD → gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__getKilled (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter — DECLARES_METHOD → gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__getPlace (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter — DECLARES_METHOD → gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter._IngameBattleRoyaleResultsViewDataFormatter__maxPlaceValue (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter — DECLARES_METHOD → gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter.getSummaryStats (Runtime class dictionary)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter — DECLARES_PROPERTY → gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter.isInSquad (Runtime property descriptor)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter — DECLARES_PROPERTY → gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter.playersCount (Runtime property descriptor)
- gui.server_events.battle_royale_formatters.IngameBattleRoyaleResultsViewDataFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.battle_royale_formatters.StatsItemType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.battle_royale_formatters._ETYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.battle_royale_formatters — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.server_events.battle_royale_formatters — IMPORTS → gui.battle_control.arena_info.vos_collections (Runtime module namespace reference)
- gui.server_events.battle_royale_formatters — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.server_events.battle_royale_formatters — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:49Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 52 relationships.
