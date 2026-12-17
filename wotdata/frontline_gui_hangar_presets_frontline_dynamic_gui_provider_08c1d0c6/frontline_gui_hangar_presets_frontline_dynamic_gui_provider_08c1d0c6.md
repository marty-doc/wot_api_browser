# frontline.gui.hangar_presets.frontline_dynamic_gui_provider runtime API

- Module: frontline.gui.hangar_presets.frontline_dynamic_gui_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:07Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "DefaultHangarDynamicGuiProvider", 
    "DefaultPresetsGetter", 
    "EpicQuestFlagsGetter", 
    "FrontlineAmmunitionSetupView", 
    "FrontlineHangarDynamicGuiProvider", 
    "FrontlineHangarVehicleMenuHelper", 
    "FrontlineLobbyHeaderHelper", 
    "FrontlineMissionsGuiHelper", 
    "FrontlinePresetsGetter", 
    "IEpicBattleMetaGameController", 
    "QUEUE_TYPE", 
    "RandomVehiclePlaylistsGuiHelper", 
    "absolute_import", 
    "dependency"
  ]
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.ARENA_BONUS_TYPE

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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_PRESETS_GETTER", 
    "_QUEUE_TYPE", 
    "_VEHICLE_AUTO_SEARCH_HELPER", 
    "_VEHICLE_MENU_HELPER", 
    "_VEHICLE_PLAYLISTS_HELPER", 
    "getPresetsGetter"
  ], 
  "bases": [
    "gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
  ]
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/default_dynamic_gui_provider.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultPresetsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_HANGAR_CONTROLS_HELPER", 
    "_QUEST_FLAGS_GETTER"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter"
  ]
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.EpicQuestFlagsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SUPPORTED_FLAGS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
  ]
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_FrontlineAmmunitionSetupView__epicController", 
    "_FrontlineAmmunitionSetupView__onEpicUpdated", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_removeListeners", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView"
  ]
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView._FrontlineAmmunitionSetupView__onEpicUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/frontline/ammunition_setup.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/frontline/ammunition_setup.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/frontline/ammunition_setup.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/frontline/ammunition_setup.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_PRESETS_GETTER", 
    "_QUEUE_TYPE", 
    "_VEHICLE_MENU_HELPER", 
    "_VEHICLE_PLAYLISTS_HELPER"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarVehicleMenuHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getMenuEntries"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_menu_helper.IHangarVehicleMenuHelper"
  ]
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarVehicleMenuHelper.getMenuEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarVehicleMenuHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_vehicle_menu_helper.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineLobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getDisabledFightTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
  ]
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/missions/missions_helpers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/missions/missions_helpers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_FrontlinePresetsGetter__epicController", 
    "_QUEST_FLAGS_GETTER", 
    "getAmmoSetupViewAlias", 
    "getHangarAlertBlock"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter"
  ]
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter.getAmmoSetupViewAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/hangar_presets/frontline_dynamic_gui_provider.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter.getHangarAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/hangar_presets/frontline_dynamic_gui_provider.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController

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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController"
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController", 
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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.QUEUE_TYPE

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

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.RandomVehiclePlaylistsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isPlaylistsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper"
  ]
}

### frontline.gui.hangar_presets.frontline_dynamic_gui_provider.RandomVehiclePlaylistsGuiHelper.isPlaylistsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_dynamic_gui_provider.RandomVehiclePlaylistsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicle_playlists_helper.py", 
    "first_line": 32, 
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

- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.DefaultPresetsGetter — INHERITS → gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.EpicQuestFlagsGetter — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView._FrontlineAmmunitionSetupView__onEpicUpdated (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView._addListeners (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView._removeListeners (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView.createToolTipContent (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineAmmunitionSetupView — INHERITS → gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarVehicleMenuHelper — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarVehicleMenuHelper.getMenuEntries (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineHangarVehicleMenuHelper — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_menu_helper.IHangarVehicleMenuHelper (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineLobbyHeaderHelper — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlineMissionsGuiHelper — INHERITS → gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter.getAmmoSetupViewAlias (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter.getHangarAlertBlock (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.FrontlinePresetsGetter — INHERITS → gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — DECLARES_PROPERTY → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.RandomVehiclePlaylistsGuiHelper — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_dynamic_gui_provider.RandomVehiclePlaylistsGuiHelper.isPlaylistsSupported (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider.RandomVehiclePlaylistsGuiHelper — INHERITS → gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_dynamic_gui_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:07Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 102 relationships.
