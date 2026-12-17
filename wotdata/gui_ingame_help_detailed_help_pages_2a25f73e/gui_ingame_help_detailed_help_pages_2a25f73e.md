# gui.ingame_help.detailed_help_pages runtime API

- Module: gui.ingame_help.detailed_help_pages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:19Z
- Symbols: 116
- Resources: 0

## Runtime symbols

### gui.ingame_help.detailed_help_pages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "ACTION_TYPE_TO_LABEL", 
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "BattleRoyalePagesBuilder", 
    "BurnOutPagesBuilder", 
    "CommandMapping", 
    "DetailedHelpPagesBuilder", 
    "DevMapsPagesBuilder", 
    "DualGunPagesBuilder", 
    "HelpHintContext", 
    "HelpPagePriority", 
    "IBattleRoyaleController", 
    "MapboxPagesBuilder", 
    "MechanicsPagesBuilder", 
    "NATIONS_NAMES", 
    "PillboxSiegePagesBuilder", 
    "R", 
    "ROLE_TYPE", 
    "ROLE_TYPE_TO_LABEL", 
    "RoleTypePagesBuilder", 
    "SiegeModePagesBuilder", 
    "SoftException", 
    "TrackWithinTrackPagesBuilder", 
    "TurboshaftEnginePagesBuilder", 
    "VehicleMechanicKeys", 
    "WheeledPagesBuilder", 
    "_logger", 
    "absolute_import", 
    "addPage", 
    "backport", 
    "buildPagesData", 
    "buildTitle", 
    "chain", 
    "collectIngameHelpPagesBuilders", 
    "dependency", 
    "findFirst", 
    "getReadableKey", 
    "getRolesActions", 
    "getVehicleMechanicsComponents", 
    "getVirtualKey", 
    "hasVehicleDescrMechanic", 
    "logging", 
    "makeHtmlString", 
    "registerIngameHelpPagesBuilders", 
    "replaceHyphenToUnderscore", 
    "text_styles", 
    "typing"
  ]
}

### gui.ingame_help.detailed_help_pages.ARENA_BONUS_TYPE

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

### gui.ingame_help.detailed_help_pages.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattleRoyalePagesBuilder__battleRoyaleController", 
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

### gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder._collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "arenaVisitor", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder.buildPages

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

### gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder._collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "arenaVisitor", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder.buildPages

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_buildKey", 
    "_collectHelpCtx", 
    "buildPages", 
    "collectHelpCtx", 
    "isExclusive", 
    "isSuitableForCtx", 
    "priority"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder._buildKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "virtualKey", 
      "keyName", 
      "isLong"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder._collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "arenaVisitor", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.buildPages

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "arenaVisitor", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.isExclusive

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.isSuitableForCtx

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_STR_PATH", 
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

### gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder._collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "arenaVisitor", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder.buildPages

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.DualGunPagesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

### gui.ingame_help.detailed_help_pages.DualGunPagesBuilder._collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.DualGunPagesBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "arenaVisitor", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.DualGunPagesBuilder.buildPages

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.DualGunPagesBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.DualGunPagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.DualGunPagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.HelpHintContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMMANDER_CAMERA", 
    "DEV_MAPS", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MECHANICS", 
    "ROLE_HELP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.ingame_help.detailed_help_pages.HelpPagePriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BURNOUT", 
    "DEFAULT", 
    "DUAL_GUN", 
    "MAPS", 
    "MECHANICS", 
    "PILLBOX_SIEGE", 
    "ROLE_TYPE", 
    "SIEGE_MODE", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "WHEELED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "place"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isModeSelector"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSubModeID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "updateNeeded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "parent", 
      "guiLoader"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.MapboxPagesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_STR_PATH", 
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

### gui.ingame_help.detailed_help_pages.MapboxPagesBuilder._collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.MapboxPagesBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "arenaVisitor", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.MapboxPagesBuilder.buildPages

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.MapboxPagesBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.MapboxPagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.MapboxPagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_VEHICLE_MECHANIC_KEYS", 
    "_VEHICLE_MECHANIC_PRIORITIES", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

### gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder._collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "arenaVisitor", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder.buildPages

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

### gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder._collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "arenaVisitor", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder.buildPages

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.ROLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ATSPG_ASSAULT", 
    "ATSPG_SNIPER", 
    "ATSPG_SUPPORT", 
    "ATSPG_UNIVERSAL", 
    "HT_ASSAULT", 
    "HT_BREAK", 
    "HT_SUPPORT", 
    "HT_UNIVERSAL", 
    "LT_SCOUT", 
    "LT_SUPPORT", 
    "LT_UNIVERSAL", 
    "MT_ASSAULT", 
    "MT_SNIPER", 
    "MT_SUPPORT", 
    "MT_UNIVERSAL", 
    "NOT_DEFINED", 
    "SPG"
  ], 
  "bases": []
}

### gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

### gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder._collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "arenaVisitor", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder.buildPages

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

### gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder._collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "arenaVisitor", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder.buildPages

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

### gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder._collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "arenaVisitor", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder.buildPages

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

### gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder._collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "arenaVisitor", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder.buildPages

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.ingame_help.detailed_help_pages.WheeledPagesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

### gui.ingame_help.detailed_help_pages.WheeledPagesBuilder._collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.WheeledPagesBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "arenaVisitor", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.WheeledPagesBuilder.buildPages

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.WheeledPagesBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.WheeledPagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ingame_help.detailed_help_pages.WheeledPagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages._logger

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

### gui.ingame_help.detailed_help_pages.addPage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "datailedList", 
      "headerTitle", 
      "title", 
      "descr", 
      "keys", 
      "image", 
      "roleImage", 
      "roleActions", 
      "hintCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.buildPagesData

- Kind: function
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctx"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.buildTitle

- Kind: function
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.ingame_help.detailed_help_pages.collectIngameHelpPagesBuilders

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
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.getReadableKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/key_mapping.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.getRolesActions

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.getVehicleMechanicsComponents

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.getVirtualKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/key_mapping.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.hasVehicleDescrMechanic

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescriptor", 
      "mechanicKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.ingame_help.detailed_help_pages.registerIngameHelpPagesBuilders

- Kind: function
- Signature: (builders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "builders"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ingame_help.detailed_help_pages.replaceHyphenToUnderscore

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
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 408, 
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

- gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder — INHERITS → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder — INHERITS → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder._buildKey (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.isExclusive (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.isSuitableForCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder — INHERITS → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.DualGunPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.DualGunPagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DualGunPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.DualGunPagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DualGunPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.DualGunPagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DualGunPagesBuilder — INHERITS → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.HelpHintContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.HelpPagePriority — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — DECLARES_PROPERTY → gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.MapboxPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.MapboxPagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.MapboxPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.MapboxPagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.MapboxPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.MapboxPagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.MapboxPagesBuilder — INHERITS → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder — INHERITS → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder — INHERITS → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder — INHERITS → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder — INHERITS → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder — INHERITS → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder — INHERITS → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.WheeledPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.WheeledPagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.WheeledPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.WheeledPagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.WheeledPagesBuilder — DECLARES_METHOD → gui.ingame_help.detailed_help_pages.WheeledPagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.WheeledPagesBuilder — INHERITS → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.ingame_help.detailed_help_pages — IMPORTS → CommandMapping (Runtime module namespace reference)
- gui.ingame_help.detailed_help_pages — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.ingame_help.detailed_help_pages — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.ingame_help.detailed_help_pages — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.ingame_help.detailed_help_pages — IMPORTS → logging (Runtime module namespace reference)
- gui.ingame_help.detailed_help_pages — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:19Z | runtime_introspection | Read-only REPL inventory: 116 symbols and 106 relationships.
