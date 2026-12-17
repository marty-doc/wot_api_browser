# gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time runtime API

- Module: gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:02Z
- Symbols: 160
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Configs", 
    "EpicBattleServerPresenter", 
    "EpicBattlesPrimeTimeView", 
    "EpicPrimeTimeMeta", 
    "IEpicBattleMetaGameController", 
    "ILobbyContext", 
    "PREBATTLE_ACTION_NAME", 
    "R", 
    "ServerListItemPresenter", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "showHangar", 
    "text_styles", 
    "time_formatters", 
    "time_utils"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildTooltip", 
    "_getEndOfCycleTooltipText"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter._buildTooltip

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter._getEndOfCycleTooltipText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_EpicBattlesPrimeTimeView__epicController", 
    "_EpicBattlesPrimeTimeView__lobbyContext", 
    "_dispose", 
    "_getController", 
    "_getCycleFinishedOnThisServerText", 
    "_getPrbActionName", 
    "_getPrbForcedActionName", 
    "_getStatusText", 
    "_getTimeText", 
    "_isAlertBGVisible", 
    "_onServerSettingsChange", 
    "_populate", 
    "_serverPresenterClass", 
    "_setBackground", 
    "_setCloseBtnVisibility", 
    "_setFullscreenModeSupported", 
    "_setHeaderText", 
    "_setShadowVisibility"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getCycleFinishedOnThisServerText

- Kind: method
- Signature: (self, cycleNumber, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cycleNumber", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getPrbActionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getPrbForcedActionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getStatusText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getTimeText

- Kind: method
- Signature: (self, serverInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._isAlertBGVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setBackground

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setCloseBtnVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setFullscreenModeSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setHeaderText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setShadowVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_prime_time.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setBackgroundSourceS", 
    "as_setCloseBtnVisibilityS", 
    "as_setFullscreenModeSupportedS", 
    "as_setHeaderTextS", 
    "as_setShadowVisibilityS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setBackgroundSourceS

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicPrimeTimeMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setCloseBtnVisibilityS

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicPrimeTimeMeta.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setFullscreenModeSupportedS

- Kind: method
- Signature: (self, isSupported)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSupported"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicPrimeTimeMeta.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setHeaderTextS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicPrimeTimeMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setShadowVisibilityS

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicPrimeTimeMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skillIDArray", 
      "vehicleCD", 
      "callback", 
      "classVehs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showDefaultTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_RES_ROOT", 
    "_ServerListItemPresenter__getPrimeTimeStatus", 
    "_ServerListItemPresenter__invalidatePrimeTimeStatus", 
    "_buildTooltip", 
    "_compare", 
    "_getIsAvailable", 
    "asDict", 
    "deltaFormatter", 
    "getName", 
    "getPeripheryID", 
    "getPingStatus", 
    "getPingValue", 
    "getShortName", 
    "getTimeLeft", 
    "invalidatePingData", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "statusDeltaFormatter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._ServerListItemPresenter__getPrimeTimeStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._ServerListItemPresenter__invalidatePrimeTimeStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._buildTooltip

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._getIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.deltaFormatter

- Kind: method
- Signature: (cls, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getPeripheryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getPingStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getPingValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getShortName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.invalidatePingData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.statusDeltaFormatter

- Kind: method
- Signature: (cls, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.showHangar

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
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 525, 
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

- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter._buildTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter._getEndOfCycleTooltipText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattleServerPresenter — INHERITS → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getCycleFinishedOnThisServerText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getPrbActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getPrbForcedActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getStatusText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._getTimeText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._isAlertBGVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._onServerSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setCloseBtnVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setFullscreenModeSupported (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView._setShadowVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicBattlesPrimeTimeView — INHERITS → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setBackgroundSourceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setCloseBtnVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setFullscreenModeSupportedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setHeaderTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta.as_setShadowVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.EpicPrimeTimeMeta — INHERITS → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._ServerListItemPresenter__getPrimeTimeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._ServerListItemPresenter__invalidatePrimeTimeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._buildTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter._getIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.asDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.deltaFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getPeripheryID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getPingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getPingValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getShortName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.getTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.invalidatePingData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter.statusDeltaFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time.ServerListItemPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time — IMPORTS → gui.shared.formatters.time_formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_prime_time — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:02Z | runtime_introspection | Read-only REPL inventory: 160 symbols and 164 relationships.
