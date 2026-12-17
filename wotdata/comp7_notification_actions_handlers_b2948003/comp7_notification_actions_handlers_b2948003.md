# comp7.notification.actions_handlers runtime API

- Module: comp7.notification.actions_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:17Z
- Symbols: 145
- Resources: 0

## Runtime symbols

### comp7.notification.actions_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "Comp7OpenPunishmentWindowHandler", 
    "FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA", 
    "IComp7Controller", 
    "ICustomizationService", 
    "IHangarSpaceSwitchController", 
    "MetaRootViews", 
    "NOTIFICATION_TYPE", 
    "NavigationDisabledActionHandler", 
    "OpenBondEquipmentSelection", 
    "OpenComp7ShopHandler", 
    "PENALTY_TYPES", 
    "_OpenPunishmentWindowHandler", 
    "absolute_import", 
    "comp7_prb_helpers", 
    "dependency", 
    "shared_events", 
    "showComp7AllRewardsSelectionWindow", 
    "showComp7BanWindow", 
    "showComp7MetaRootTab"
  ]
}

### comp7.notification.actions_handlers.ARENA_BONUS_TYPE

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

### comp7.notification.actions_handlers.Comp7OpenPunishmentWindowHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers._OpenPunishmentWindowHandler"
  ]
}

### comp7.notification.actions_handlers.Comp7OpenPunishmentWindowHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.Comp7OpenPunishmentWindowHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/actions_handlers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_TIME", 
    "ARENA_TYPE_ID", 
    "BAN_DURATION", 
    "COMP7_IS_QUALIFICATION", 
    "COMP7_PENALTY", 
    "IS_AFK_VIOLATION", 
    "PENALTY_TYPE", 
    "PUNISHMENT_REASON"
  ], 
  "bases": []
}

### comp7.notification.actions_handlers.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.notification.actions_handlers.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

### comp7.notification.actions_handlers.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

### comp7.notification.actions_handlers.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

### comp7.notification.actions_handlers.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

### comp7.notification.actions_handlers.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

### comp7.notification.actions_handlers.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

### comp7.notification.actions_handlers.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

### comp7.notification.actions_handlers.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

### comp7.notification.actions_handlers.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

### comp7.notification.actions_handlers.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

### comp7.notification.actions_handlers.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

### comp7.notification.actions_handlers.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

### comp7.notification.actions_handlers.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

### comp7.notification.actions_handlers.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

### comp7.notification.actions_handlers.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

### comp7.notification.actions_handlers.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "retryTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

### comp7.notification.actions_handlers.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.notification.actions_handlers.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

### comp7.notification.actions_handlers.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

### comp7.notification.actions_handlers.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IHangarSpaceSwitchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "hangarSpaceUpdate", 
    "lockHangarOverride", 
    "onCheckSceneChange", 
    "onSpaceUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.notification.actions_handlers.IHangarSpaceSwitchController.hangarSpaceUpdate

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IHangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.IHangarSpaceSwitchController.lockHangarOverride

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.IHangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.MetaRootViews

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.notification.actions_handlers.NOTIFICATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "LOOTBOX_SYSTEM_START", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.notification.actions_handlers.NavigationDisabledActionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_NavigationDisabledActionHandler__showMessage", 
    "_canNavigate", 
    "doAction", 
    "handleAction", 
    "prbDispatcher"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### comp7.notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.NavigationDisabledActionHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.NavigationDisabledActionHandler._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.NavigationDisabledActionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.NavigationDisabledActionHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.NavigationDisabledActionHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.NavigationDisabledActionHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.NavigationDisabledActionHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.NavigationDisabledActionHandler"
}

### comp7.notification.actions_handlers.OpenBondEquipmentSelection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### comp7.notification.actions_handlers.OpenBondEquipmentSelection.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.OpenBondEquipmentSelection", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/actions_handlers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.OpenBondEquipmentSelection.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.OpenBondEquipmentSelection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/actions_handlers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.OpenBondEquipmentSelection.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.OpenBondEquipmentSelection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/actions_handlers.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.OpenComp7ShopHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_OpenComp7ShopHandler__comp7Controller", 
    "_OpenComp7ShopHandler__customizationService", 
    "_OpenComp7ShopHandler__goToShop", 
    "_OpenComp7ShopHandler__onC11nVisibilityChanged", 
    "_OpenComp7ShopHandler__onSpaceUpdated", 
    "_OpenComp7ShopHandler__spaceSwitchController", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### comp7.notification.actions_handlers.OpenComp7ShopHandler._OpenComp7ShopHandler__goToShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.OpenComp7ShopHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/actions_handlers.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.OpenComp7ShopHandler._OpenComp7ShopHandler__onC11nVisibilityChanged

- Kind: method
- Signature: (self, isC11nVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.OpenComp7ShopHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isC11nVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/actions_handlers.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.OpenComp7ShopHandler._OpenComp7ShopHandler__onSpaceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.OpenComp7ShopHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/actions_handlers.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.OpenComp7ShopHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.OpenComp7ShopHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/actions_handlers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.OpenComp7ShopHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.OpenComp7ShopHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/actions_handlers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.OpenComp7ShopHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers.OpenComp7ShopHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/actions_handlers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.PENALTY_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BAN", 
    "PENALTY", 
    "WARNING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.notification.actions_handlers._OpenPunishmentWindowHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### comp7.notification.actions_handlers._OpenPunishmentWindowHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers._OpenPunishmentWindowHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers._OpenPunishmentWindowHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers._OpenPunishmentWindowHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers._OpenPunishmentWindowHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.actions_handlers._OpenPunishmentWindowHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.showComp7AllRewardsSelectionWindow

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
    "filename": "comp7/scripts/client/comp7/gui/shared/event_dispatcher.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.actions_handlers.showComp7BanWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_dispatcher.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.notification.actions_handlers.showComp7MetaRootTab

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tabId"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/shared/event_dispatcher.py", 
    "first_line": 32, 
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

- comp7.notification.actions_handlers.Comp7OpenPunishmentWindowHandler — DECLARES_METHOD → comp7.notification.actions_handlers.Comp7OpenPunishmentWindowHandler.handleAction (Runtime class dictionary)
- comp7.notification.actions_handlers.Comp7OpenPunishmentWindowHandler — INHERITS → notification.actions_handlers._OpenPunishmentWindowHandler (Runtime class __bases__)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_METHOD → comp7.notification.actions_handlers.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.notification.actions_handlers.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.notification.actions_handlers.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.notification.actions_handlers.IComp7Controller.bans (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.notification.actions_handlers.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.notification.actions_handlers.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.notification.actions_handlers.IComp7Controller.isElite (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.notification.actions_handlers.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.notification.actions_handlers.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.notification.actions_handlers.IComp7Controller.progression (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.notification.actions_handlers.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.notification.actions_handlers.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.notification.actions_handlers.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.notification.actions_handlers.IComp7Controller.rating (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.notification.actions_handlers.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.notification.actions_handlers.IComp7Controller.subModes (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.notification.actions_handlers.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.notification.actions_handlers.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.buyItems (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.closeCustomization (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.createCtx (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.destroyCtx (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.fini (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getCamouflages (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getCtx (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getHightlighter (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getItemByCD (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getItemByID (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getItems (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getPaints (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getStyles (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.highlightRegions (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.init (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.selectRegions (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.sellItem (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.setDOFparams (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.showCustomization (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.startHighlighter (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → comp7.notification.actions_handlers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_PROPERTY → comp7.notification.actions_handlers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- comp7.notification.actions_handlers.ICustomizationService — DECLARES_PROPERTY → comp7.notification.actions_handlers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- comp7.notification.actions_handlers.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.notification.actions_handlers.IHangarSpaceSwitchController — DECLARES_METHOD → comp7.notification.actions_handlers.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- comp7.notification.actions_handlers.IHangarSpaceSwitchController — DECLARES_METHOD → comp7.notification.actions_handlers.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- comp7.notification.actions_handlers.IHangarSpaceSwitchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.notification.actions_handlers.MetaRootViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.notification.actions_handlers.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → comp7.notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage (Runtime class dictionary)
- comp7.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → comp7.notification.actions_handlers.NavigationDisabledActionHandler._canNavigate (Runtime class dictionary)
- comp7.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → comp7.notification.actions_handlers.NavigationDisabledActionHandler.doAction (Runtime class dictionary)
- comp7.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → comp7.notification.actions_handlers.NavigationDisabledActionHandler.handleAction (Runtime class dictionary)
- comp7.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_PROPERTY → comp7.notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher (Runtime property descriptor)
- comp7.notification.actions_handlers.NavigationDisabledActionHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- comp7.notification.actions_handlers.OpenBondEquipmentSelection — DECLARES_METHOD → comp7.notification.actions_handlers.OpenBondEquipmentSelection.doAction (Runtime class dictionary)
- comp7.notification.actions_handlers.OpenBondEquipmentSelection — DECLARES_METHOD → comp7.notification.actions_handlers.OpenBondEquipmentSelection.getActions (Runtime class dictionary)
- comp7.notification.actions_handlers.OpenBondEquipmentSelection — DECLARES_METHOD → comp7.notification.actions_handlers.OpenBondEquipmentSelection.getNotType (Runtime class dictionary)
- comp7.notification.actions_handlers.OpenBondEquipmentSelection — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- comp7.notification.actions_handlers.OpenComp7ShopHandler — DECLARES_METHOD → comp7.notification.actions_handlers.OpenComp7ShopHandler._OpenComp7ShopHandler__goToShop (Runtime class dictionary)
- comp7.notification.actions_handlers.OpenComp7ShopHandler — DECLARES_METHOD → comp7.notification.actions_handlers.OpenComp7ShopHandler._OpenComp7ShopHandler__onC11nVisibilityChanged (Runtime class dictionary)
- comp7.notification.actions_handlers.OpenComp7ShopHandler — DECLARES_METHOD → comp7.notification.actions_handlers.OpenComp7ShopHandler._OpenComp7ShopHandler__onSpaceUpdated (Runtime class dictionary)
- comp7.notification.actions_handlers.OpenComp7ShopHandler — DECLARES_METHOD → comp7.notification.actions_handlers.OpenComp7ShopHandler.doAction (Runtime class dictionary)
- comp7.notification.actions_handlers.OpenComp7ShopHandler — DECLARES_METHOD → comp7.notification.actions_handlers.OpenComp7ShopHandler.getActions (Runtime class dictionary)
- comp7.notification.actions_handlers.OpenComp7ShopHandler — DECLARES_METHOD → comp7.notification.actions_handlers.OpenComp7ShopHandler.getNotType (Runtime class dictionary)
- comp7.notification.actions_handlers.OpenComp7ShopHandler — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- comp7.notification.actions_handlers.PENALTY_TYPES — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.notification.actions_handlers._OpenPunishmentWindowHandler — DECLARES_METHOD → comp7.notification.actions_handlers._OpenPunishmentWindowHandler.getActions (Runtime class dictionary)
- comp7.notification.actions_handlers._OpenPunishmentWindowHandler — DECLARES_METHOD → comp7.notification.actions_handlers._OpenPunishmentWindowHandler.getNotType (Runtime class dictionary)
- comp7.notification.actions_handlers._OpenPunishmentWindowHandler — DECLARES_METHOD → comp7.notification.actions_handlers._OpenPunishmentWindowHandler.handleAction (Runtime class dictionary)
- comp7.notification.actions_handlers._OpenPunishmentWindowHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- comp7.notification.actions_handlers — IMPORTS → comp7.gui.prb_control.entities.comp7_prb_helpers (Runtime module namespace reference)
- comp7.notification.actions_handlers — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7.notification.actions_handlers — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:17Z | runtime_introspection | Read-only REPL inventory: 145 symbols and 143 relationships.
