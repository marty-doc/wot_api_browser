# battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view runtime API

- Module: battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:44Z
- Symbols: 421
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "Any", 
    "BREvents", 
    "BRSections", 
    "BackportContextMenuWindow", 
    "BackportTooltipWindow", 
    "BattlePassProgress", 
    "BattleResultViewModel", 
    "BattleResultsEnv", 
    "BattleRewardItemModel", 
    "BattleRoyaleBattleResultsView", 
    "BattleRoyaleBattleResultsWindow", 
    "BattleRoyalePlatoonEvent", 
    "BattleRoyaleSubMode", 
    "BattleType", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "Dict", 
    "EVENT_BUS_SCOPE", 
    "HANGAR_HEADER_QUESTS", 
    "IBRProgressionOnTokensController", 
    "IBattleResultsService", 
    "IBattleRoyaleController", 
    "IConnectionManager", 
    "ILobbyContext", 
    "IPlatoonController", 
    "IPrbListener", 
    "LeaderboardConstants", 
    "MessengerStorageDescriptor", 
    "OrderedDict", 
    "PlaceModel", 
    "R", 
    "RewardCurrencyTooltipView", 
    "RowModel", 
    "SoftException", 
    "SoundGroups", 
    "StatItemModel", 
    "TOOLTIPS_CONSTANTS", 
    "TYPE_CHECKING", 
    "TooltipConstantsModel", 
    "UsersStorage", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "_BATTLE_REWARD_TYPES", 
    "_BR_POINTS_ICON", 
    "_HIDDEN_BONUSES_WITH_ZERO_VALUES", 
    "_INVALID_PREBATTLE_ID", 
    "_THE_BEST_PLACE", 
    "_TOURNAMENT_ARENA_BONUS_TYPES", 
    "absolute_import", 
    "backport", 
    "createContextMenuData", 
    "createTooltipData", 
    "dependency", 
    "event_dispatcher", 
    "first", 
    "parseTokenBonusCount", 
    "setEventInfo", 
    "viewitems", 
    "viewvalues"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ARENA_BONUS_TYPE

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "AIRDROP_SPAWNED", 
    "AIRSTRIKE_AFFECTS", 
    "BATTLE_DEFEAT", 
    "BATTLE_STARTED", 
    "BATTLE_SUMMARY_SHOW", 
    "BATTLE_WIN", 
    "BERSERKER_ACTIVATION", 
    "BERSERKER_DEACTIVATION", 
    "BERSERKER_PULSE_RED", 
    "BR_CLING_BRANDER_DESTROYED", 
    "BR_FIRE_CIRCLE_ENTERED", 
    "BR_FIRE_CIRCLE_LEFT", 
    "BR_RESULT_PROGRESS_BAR_STOP", 
    "BR_SHOT_PASSION_AFFECT", 
    "BR_SHOT_PASSION_AFFECT_OFF", 
    "BR_SMOKE_DAMGE_AREA_ENTER", 
    "BR_SMOKE_DAMGE_AREA_EXIT", 
    "CHARGE_REVIVAL", 
    "DEATHZONE_ENTER", 
    "DEATHZONE_EXIT", 
    "ENEMY_KILLED", 
    "EQUIPMENT_ACTIVATED", 
    "EQUIPMENT_DEACTIVATED", 
    "EQUIPMENT_PREPARING", 
    "HEAL_POINT_ENTER", 
    "HEAL_POINT_EXIT", 
    "INSTALL_MODULE", 
    "INSTALL_MODULE_CHASSIS", 
    "INSTALL_MODULE_HULL", 
    "KAMIKAZE_DETECTED", 
    "KAMIKAZE_HITS_TARGET", 
    "KAMIKAZE_TARGET_LOST", 
    "LEVEL_UP", 
    "LEVEL_UP_MAX", 
    "LOOT_PICKUP_DONE", 
    "LOOT_PICKUP_START", 
    "LOOT_PICKUP_STOP", 
    "MINEFIELD_ACTIVATION", 
    "MINEFIELD_HIT_TARGET", 
    "MINEFIELD_TIMER", 
    "MINEFIELD_TIMER_RTPC", 
    "MINEFIELD_TIMER_STOP", 
    "PHASE_MIDDLE", 
    "PLATOON_REVIVAL_POSSIBLE", 
    "PLATOON_REVIVAL_POSSIBLE_SOON", 
    "PLAYER_LEVEL_MIDDLE", 
    "RADAR_ACTIVATED", 
    "RADAR_ACTIVATED_SQUAD", 
    "REBORN", 
    "REPAIR_POINT_ENTER", 
    "REPAIR_POINT_EXIT", 
    "REVIVAL_EXPIRE_SOON", 
    "REVIVAL_IMPOSSIBLE", 
    "SOLO_ENEMIES_AMOUNT", 
    "SPAWN_ALLY", 
    "SPAWN_MINE", 
    "SPAWN_TIMER", 
    "SPAWN_TIMER_WARNING", 
    "SQUAD_ENEMIES_AMOUNT", 
    "TRAP_POINT_ENTER", 
    "TRAP_POINT_EXIT", 
    "UPGRADE_PANEL_HIDE", 
    "UPGRADE_PANEL_SHOW", 
    "VEH_CONFIGURATOR_HIDE", 
    "VEH_CONFIGURATOR_SHOW", 
    "getSoundObject", 
    "playSound", 
    "playSoundPos"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents.getSoundObject

- Kind: method
- Signature: (name, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "pos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents.playSound

- Kind: method
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents.playSoundPos

- Kind: method
- Signature: (eventName, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "eventName", 
      "pos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BRSections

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BP_STATE_BOUGHT", 
    "BP_STATE_DISABLED", 
    "BP_STATE_NORMAL", 
    "PROGRESSION_COMPLETED", 
    "PROGRESSION_IN_PROGRESS", 
    "_initialize", 
    "getBattlePassState", 
    "getChapterID", 
    "getChapterState", 
    "getCurrentLevel", 
    "getCurrentLevelPoints", 
    "getEarnedPoints", 
    "getFreePoints", 
    "getHasExtra", 
    "getIsBattlePassPurchased", 
    "getMaxPoints", 
    "getProgressionState", 
    "getSeasonNum", 
    "onSubmitClick", 
    "setBattlePassState", 
    "setChapterID", 
    "setChapterState", 
    "setCurrentLevel", 
    "setCurrentLevelPoints", 
    "setEarnedPoints", 
    "setFreePoints", 
    "setHasExtra", 
    "setIsBattlePassPurchased", 
    "setMaxPoints", 
    "setProgressionState", 
    "setSeasonNum"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getBattlePassState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getChapterState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getCurrentLevelPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getEarnedPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getHasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getIsBattlePassPurchased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getMaxPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setBattlePassState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setChapterID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setChapterState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setCurrentLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setCurrentLevelPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setEarnedPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setFreePoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setHasExtra

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setIsBattlePassPurchased

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setMaxPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setProgressionState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setSeasonNum

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_pass_progress.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "eventInfo", 
    "getEventInfoType", 
    "getLeaderboardLobbyModelType", 
    "getMapName", 
    "getPersonalResultsType", 
    "leaderboardLobbyModel", 
    "personalResults", 
    "setMapName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.battle_royale.battle_results.br_base_view_model.BrBaseViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_result_view_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.eventInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.getEventInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_result_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.getLeaderboardLobbyModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_result_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.getMapName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_result_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.getPersonalResultsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_result_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.leaderboardLobbyModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.personalResults

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.setMapName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/battle_result_view_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_clearMusicEvent", 
    "_getLastWinStatus", 
    "_onMusicFinished", 
    "_sounds", 
    "sessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv._clearMusicEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv._getLastWinStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv._onMusicFinished

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCompleted"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BATTLE_PASS_POINTS", 
    "BATTLE_ROYALE_COIN", 
    "BR_PROGRESSION_TOKEN", 
    "CREDITS", 
    "CRYSTALS", 
    "PROGRESSION_POINTS", 
    "ST_PATRICK_COIN", 
    "XP", 
    "_initialize", 
    "getType", 
    "getValue", 
    "setType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/personal/battle_reward_item_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/personal/battle_reward_item_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/personal/battle_reward_item_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/personal/battle_reward_item_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/personal/battle_reward_item_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "_BattleRoyaleBattleResultsView__ally", 
    "_BattleRoyaleBattleResultsView__arenaBonusType", 
    "_BattleRoyaleBattleResultsView__arenaUniqueID", 
    "_BattleRoyaleBattleResultsView__battleResults", 
    "_BattleRoyaleBattleResultsView__brController", 
    "_BattleRoyaleBattleResultsView__brProgressionController", 
    "_BattleRoyaleBattleResultsView__connectionMgr", 
    "_BattleRoyaleBattleResultsView__data", 
    "_BattleRoyaleBattleResultsView__getAchievementTooltipParameters", 
    "_BattleRoyaleBattleResultsView__getBattlePassPointsTotal", 
    "_BattleRoyaleBattleResultsView__getBonusTooltipParameters", 
    "_BattleRoyaleBattleResultsView__getBrProgressionTokenCount", 
    "_BattleRoyaleBattleResultsView__getEarnedRewards", 
    "_BattleRoyaleBattleResultsView__getFinancialData", 
    "_BattleRoyaleBattleResultsView__getFinishReason", 
    "_BattleRoyaleBattleResultsView__getQuestsTooltipParameters", 
    "_BattleRoyaleBattleResultsView__getStats", 
    "_BattleRoyaleBattleResultsView__getTooltipParametersCreator", 
    "_BattleRoyaleBattleResultsView__hasPremium", 
    "_BattleRoyaleBattleResultsView__isCommander", 
    "_BattleRoyaleBattleResultsView__isObserverResult", 
    "_BattleRoyaleBattleResultsView__isSquadMode", 
    "_BattleRoyaleBattleResultsView__isTournament", 
    "_BattleRoyaleBattleResultsView__lobbyContext", 
    "_BattleRoyaleBattleResultsView__normalizeTooltipID", 
    "_BattleRoyaleBattleResultsView__onBattlePassClick", 
    "_BattleRoyaleBattleResultsView__onInviteToPlatoonClick", 
    "_BattleRoyaleBattleResultsView__onLeavedPlatoon", 
    "_BattleRoyaleBattleResultsView__parseProgressionTokenCount", 
    "_BattleRoyaleBattleResultsView__platoonCtrl", 
    "_BattleRoyaleBattleResultsView__setBattleRewards", 
    "_BattleRoyaleBattleResultsView__setBattleRewardsWithPremium", 
    "_BattleRoyaleBattleResultsView__setCommonInfo", 
    "_BattleRoyaleBattleResultsView__setCompletedQuests", 
    "_BattleRoyaleBattleResultsView__setFinishResult", 
    "_BattleRoyaleBattleResultsView__setIsPlatoonWindowOpen", 
    "_BattleRoyaleBattleResultsView__setLeaderboard", 
    "_BattleRoyaleBattleResultsView__setMapName", 
    "_BattleRoyaleBattleResultsView__setPersonalResult", 
    "_BattleRoyaleBattleResultsView__setPlayerBattleTypeStatus", 
    "_BattleRoyaleBattleResultsView__setStats", 
    "_BattleRoyaleBattleResultsView__setUserName", 
    "_BattleRoyaleBattleResultsView__squadCreatedByInvite", 
    "_BattleRoyaleBattleResultsView__tooltipParametersCreator", 
    "_BattleRoyaleBattleResultsView__tooltipsData", 
    "_BattleRoyaleBattleResultsView__update", 
    "_BattleRoyaleBattleResultsView__updateBattlePass", 
    "_BattleRoyaleBattleResultsView__updateSquadState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_initialize", 
    "_onLoading", 
    "arenaUniqueID", 
    "createContextMenu", 
    "createToolTip", 
    "createToolTipContent", 
    "usersStorage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getAchievementTooltipParameters

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getBattlePassPointsTotal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getBonusTooltipParameters

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getBrProgressionTokenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getEarnedRewards

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getFinancialData

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getFinishReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getQuestsTooltipParameters

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getTooltipParametersCreator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__hasPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__isCommander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__isSquadMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__isTournament

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__normalizeTooltipID

- Kind: method
- Signature: (tooltipID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tooltipID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__onBattlePassClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__onInviteToPlatoonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__onLeavedPlatoon

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__parseProgressionTokenCount

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setBattleRewards

- Kind: method
- Signature: (self, rewardsModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardsModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setBattleRewardsWithPremium

- Kind: method
- Signature: (self, rewardsModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardsModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setCommonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setCompletedQuests

- Kind: method
- Signature: (self, personalModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "personalModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setFinishResult

- Kind: method
- Signature: (self, personalResultsModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "personalResultsModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setIsPlatoonWindowOpen

- Kind: method
- Signature: (self, isOpen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOpen"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setLeaderboard

- Kind: method
- Signature: (self, leaderboardModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leaderboardModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setMapName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setPersonalResult

- Kind: method
- Signature: (self, personalModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "personalModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setPlayerBattleTypeStatus

- Kind: method
- Signature: (self, statusModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "statusModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setStats

- Kind: method
- Signature: (self, statsModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "statsModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setUserName

- Kind: method
- Signature: (model, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__updateBattlePass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__updateSquadState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_result_view/battle_result_view.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyalePlatoonEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "LEAVED_PLATOON"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleSubMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL_RANGE", 
    "SOLO_DYNAMIC_MODE_ID", 
    "SOLO_MODE_ID", 
    "SQUAD_MODE_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "PLATOON", 
    "RANDOMPLATOON", 
    "SOLO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.CONTEXT_MENU_HANDLER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.EVENT_BUS_SCOPE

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.HANGAR_HEADER_QUESTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "HANGAR_QUEST_FLAG_LINKAGE", 
    "QUEST_GROUP_BATTLE_PASS", 
    "QUEST_GROUP_COMMON", 
    "QUEST_GROUP_EVENTS", 
    "QUEST_GROUP_MARATHON", 
    "QUEST_GROUP_PERSONAL", 
    "QUEST_GROUP_RANKED_DAILY", 
    "QUEST_TYPE_BATTLE_ROYALE", 
    "QUEST_TYPE_COMMON", 
    "QUEST_TYPE_EVENT", 
    "QUEST_TYPE_MAPBOX", 
    "QUEST_TYPE_MARATHON", 
    "QUEST_TYPE_PERSONAL_PM2", 
    "QUEST_TYPE_PERSONAL_REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PROGRESSION_COMPLETE_TOKEN", 
    "fini", 
    "getCurPoints", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.getProgessionPointsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.isFinished

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.saveCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startAutoSearchOnUnitJoin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "mapID", 
      "entity", 
      "currentVehicle", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skipAmmocheck", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.LeaderboardConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LIST_TYPE_BR_PLATOON", 
    "LIST_TYPE_BR_SOLO", 
    "ROW_TYPE_BR_ENEMY", 
    "ROW_TYPE_BR_PLATOON", 
    "ROW_TYPE_BR_PLAYER", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.LeaderboardConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.LeaderboardConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/leaderboard/leaderboard_constants.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.MessengerStorageDescriptor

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.MessengerStorageDescriptor", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getIsSquadMode", 
    "getPlace", 
    "getPlayersList", 
    "getPlayersListType", 
    "setIsSquadMode", 
    "setPlace", 
    "setPlayersList"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/place_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.getIsSquadMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/place_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.getPlace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/place_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.getPlayersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/place_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.getPlayersListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/place_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.setIsSquadMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/place_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.setPlace

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/place_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.setPlayersList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/place_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_RewardCurrencyTooltipView__battleResults", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/tooltips/reward_currency_tooltip_view.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getAnonymizerNick", 
    "getType", 
    "getUserType", 
    "setAnonymizerNick", 
    "setType", 
    "user"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/row_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.getAnonymizerNick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/row_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/row_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.getUserType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/row_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.setAnonymizerNick

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/row_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/row_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.user

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.SoftException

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getCurrentValue", 
    "getMaxValue", 
    "getType", 
    "getWreathImage", 
    "setCurrentValue", 
    "setMaxValue", 
    "setType", 
    "setWreathImage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/personal/stat_item_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.getCurrentValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/personal/stat_item_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.getMaxValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/personal/stat_item_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/personal/stat_item_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.getWreathImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/personal/stat_item_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.setCurrentValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/personal/stat_item_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.setMaxValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/personal/stat_item_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/personal/stat_item_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.setWreathImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/personal/stat_item_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TooltipConstantsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ACHIEVEMENT_TOOLTIP", 
    "BONUS_TOOLTIP", 
    "QUEST_COMPLETE_TOOLTIP", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TooltipConstantsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TooltipConstantsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/tooltip_constants_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage", 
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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view._BR_POINTS_ICON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view._INVALID_PREBATTLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view._THE_BEST_PLACE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.createContextMenuData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "contextMenuType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.first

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.parseTokenBonusCount

- Kind: function
- Signature: (bonus, tokenName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonus", 
      "tokenName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.setEventInfo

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.viewitems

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

### battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.viewvalues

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

- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents.getSoundObject (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents.playSound (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents.playSoundPos (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BREvents — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BRSections — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportContextMenuWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getBattlePassState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getChapterID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getChapterState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getCurrentLevel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getCurrentLevelPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getEarnedPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getFreePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getHasExtra (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getIsBattlePassPurchased (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getMaxPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getProgressionState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.getSeasonNum (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setBattlePassState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setChapterID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setChapterState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setCurrentLevel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setCurrentLevelPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setEarnedPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setFreePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setHasExtra (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setIsBattlePassPurchased (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setMaxPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setProgressionState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress.setSeasonNum (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattlePassProgress — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.getEventInfoType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.getLeaderboardLobbyModelType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.getMapName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.getPersonalResultsType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.setMapName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.eventInfo (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.leaderboardLobbyModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel.personalResults (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultViewModel — INHERITS → gui.impl.gen.view_models.views.battle_royale.battle_results.br_base_view_model.BrBaseViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv._clearMusicEvent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv._onMusicFinished (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv.start (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv.stop (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleResultsEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel.getType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel.getValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel.setType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel.setValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRewardItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getAchievementTooltipParameters (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getBattlePassPointsTotal (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getBonusTooltipParameters (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getBrProgressionTokenCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getEarnedRewards (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getFinancialData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getFinishReason (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getQuestsTooltipParameters (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__getTooltipParametersCreator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__hasPremium (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__isCommander (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__isSquadMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__isTournament (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__normalizeTooltipID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__onBattlePassClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__onInviteToPlatoonClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__onLeavedPlatoon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__parseProgressionTokenCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setBattleRewards (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setBattleRewardsWithPremium (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setCommonInfo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setCompletedQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setFinishResult (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setIsPlatoonWindowOpen (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setLeaderboard (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setMapName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setPersonalResult (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setPlayerBattleTypeStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__setUserName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__updateBattlePass (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._BattleRoyaleBattleResultsView__updateSquadState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._getListeners (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView.createContextMenu (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView.arenaUniqueID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsView — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleBattleResultsWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyalePlatoonEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleRoyaleSubMode — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.BattleType — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.CONTEXT_MENU_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.HANGAR_HEADER_QUESTS — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.setSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.isEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController.isFinished (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBRProgressionOnTokensController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.postResult (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.requestResults (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.disconnect (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.initiateConnection (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.isConnected (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.isDisconnected (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.isStandalone (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.setLastLogin (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.areaID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.availableHosts (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.connectionMethod (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.databaseID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.lastLoginName (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.loginName (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.peripheryID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.serverUserName (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager.url (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getCredentials (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.setCredentials (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.destroyUI (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getChannelController (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPermissions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getQueueType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isInQueue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isInSearch (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.startSearch (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener.startPrbListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener.stopPrbListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener.prbDispatcher (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener.prbEntity (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.LeaderboardConstants — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.LeaderboardConstants._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.LeaderboardConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.MessengerStorageDescriptor — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.MessengerStorageDescriptor.get (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.copy (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.fromkeys (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.items (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.iteritems (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.iterkeys (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.itervalues (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.keys (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.move_to_end (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.pop (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.popitem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.setdefault (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict.values (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.getIsSquadMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.getPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.getPlayersList (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.getPlayersListType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.setIsSquadMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.setPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel.setPlayersList (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.PlaceModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RewardCurrencyTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.getAnonymizerNick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.getType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.getUserType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.setAnonymizerNick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.setType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel.user (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.RowModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.getCurrentValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.getMaxValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.getType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.getWreathImage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.setCurrentValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.setMaxValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.setType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel.setWreathImage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.StatItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TooltipConstantsModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TooltipConstantsModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.TooltipConstantsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage._getCachedData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage._getServerRevKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage._setCachedData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.addEmptyGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.addUser (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.all (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.clearBreakers (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getEmptyGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getGroupsDict (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getList (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getOpenedGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getUser (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.getUserGuiType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.isClanMember (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.isGroupEmpty (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.isGroupExists (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.markAsBreaker (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.reduce (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.removeTags (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.removeUser (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.setClanMembersList (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.setOpenedGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.setUser (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage.switch (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl._onClosed (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl._onMinimize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl.cascade (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl.center (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl.move (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl.area (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl.windowModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view — IMPORTS → SoundGroups (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.battle_result_view.battle_result_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:44Z | runtime_introspection | Read-only REPL inventory: 421 symbols and 416 relationships.
