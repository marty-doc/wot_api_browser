# comp7.gui.event_boards.event_boards_items runtime API

- Module: comp7.gui.event_boards.event_boards_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:53:51Z
- Symbols: 116
- Resources: 0

## Runtime symbols

### comp7.gui.event_boards.event_boards_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "AggregatedDailyData", 
    "BattleUnitTypeData", 
    "Comp7LeaderBoard", 
    "Comp7PlayerProgression", 
    "DailyData", 
    "DailyVehicleData", 
    "IComp7Controller", 
    "IItemsCache", 
    "IPlayerProgression", 
    "LeaderBoard", 
    "_dateStrToDatetime", 
    "absolute_import", 
    "datetime", 
    "descriptor", 
    "division", 
    "first", 
    "getComp7DossierStats", 
    "getPlayerDivisionByDvsnID", 
    "getRankEnumValue", 
    "isDataSchemaValid", 
    "math", 
    "reprSlots", 
    "time_utils", 
    "typing", 
    "viewvalues"
  ]
}

### comp7.gui.event_boards.event_boards_items.AggregatedDailyData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_AggregatedDailyData__allDaysData", 
    "_AggregatedDailyData__getMaxAchievedRank", 
    "_AggregatedDailyData__getMaxDayAndRating", 
    "_comp7Ctrl", 
    "maxAchievedRank", 
    "maxRating", 
    "maxRatingDay"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.event_boards.event_boards_items.AggregatedDailyData._AggregatedDailyData__getMaxAchievedRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.AggregatedDailyData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/event_boards/event_boards_items.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.AggregatedDailyData._AggregatedDailyData__getMaxDayAndRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.AggregatedDailyData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/event_boards/event_boards_items.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.BattleUnitTypeData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "platoon", 
    "solo", 
    "superPlatoon", 
    "total"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EXPECTED_FIELDS_META", 
    "_Comp7LeaderBoard__CUSTOM_EXPECTED_FIELDS_META", 
    "getLastEliteUserPosition", 
    "getLastEliteUserRating", 
    "getRecordsCount", 
    "setData"
  ], 
  "bases": [
    "gui.event_boards.event_boards_items.LeaderBoard"
  ]
}

### comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard.getLastEliteUserPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/event_boards/event_boards_items.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard.getLastEliteUserRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/event_boards/event_boards_items.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard.getRecordsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/event_boards/event_boards_items.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard.setData

- Kind: method
- Signature: (self, rawData, leaderboardID, infoType, leaderboardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "rawData", 
      "leaderboardID", 
      "infoType", 
      "leaderboardType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/event_boards/event_boards_items.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_Comp7PlayerProgression__getBusinessDate", 
    "_Comp7PlayerProgression__isPrimeHourBefore", 
    "_DAYS_FIELD", 
    "_EXPECTED_DAY_FIELDS", 
    "_EXPECTED_META_FIELDS", 
    "_EXPECTED_ROOT_FIELDS", 
    "_EXPECTED_VEHICLE_FIELDS", 
    "_META_FIELD", 
    "_comp7Ctrl", 
    "_isDataStructureValid", 
    "_itemsCache", 
    "aggregatedDailyData", 
    "allDaysData", 
    "getSeasonStats", 
    "getTop3SeasonVehicles", 
    "getVehicleSeasonStats", 
    "lastUpdateTime", 
    "todayIndex"
  ], 
  "bases": [
    "gui.event_boards.event_boards_items.IPlayerProgression"
  ]
}

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression._Comp7PlayerProgression__getBusinessDate

- Kind: method
- Signature: (self, dt, ranksConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dt", 
      "ranksConfig"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/event_boards/event_boards_items.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression._Comp7PlayerProgression__isPrimeHourBefore

- Kind: method
- Signature: (self, hour)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hour"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/event_boards/event_boards_items.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression._isDataStructureValid

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/event_boards/event_boards_items.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.aggregatedDailyData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression"
}

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.allDaysData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression"
}

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.getSeasonStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/event_boards/event_boards_items.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.getTop3SeasonVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/event_boards/event_boards_items.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.getVehicleSeasonStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehCD", 
      "seasonNumber"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/event_boards/event_boards_items.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.lastUpdateTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression"
}

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.todayIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression"
}

### comp7.gui.event_boards.event_boards_items.DailyData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_DailyData__getSortedTopDailyVehiclesCDs", 
    "_itemsCache", 
    "avgDmgDealt", 
    "avgPrestige", 
    "dataPerVehicle", 
    "date", 
    "dayIndex", 
    "dayPlayerRank", 
    "dayRatingPlayerDivision", 
    "diffRatingPoints", 
    "inactivityPenalty", 
    "isQualification", 
    "lastActivityPoints", 
    "lastDivision", 
    "lastRatingPoints", 
    "maxDamage", 
    "maxDamageVehicle", 
    "maxDivisionIndex", 
    "maxPlayerRank", 
    "maxPrestigePoints", 
    "maxPrestigePointsVehicle", 
    "maxRatingPoints", 
    "topVehiclesCDs", 
    "totalBattles", 
    "totalDamage", 
    "totalDrawCount", 
    "totalLossCount", 
    "totalPlatoonBattles", 
    "totalPrestigePoints", 
    "totalSoloBattles", 
    "totalSuperPlatoonBattles", 
    "totalWinsCount", 
    "winsEfficiency"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.event_boards.event_boards_items.DailyData._DailyData__getSortedTopDailyVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.DailyData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/event_boards/event_boards_items.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.DailyVehicleData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "avgDamage", 
    "avgDamageAssisted", 
    "avgPrestigePoints", 
    "battleCountDrawPerUnitType", 
    "battleCountLossPerUnitType", 
    "battleCountWinPerUnitType", 
    "battleLengthTotalSecondsPerUnitType", 
    "damageEfficiency", 
    "damageReceivedPerUnitType", 
    "dayIndex", 
    "firstBattleTimestampsPerUnitType", 
    "fragsEfficiency", 
    "fragsPerUnitType", 
    "lastBattleTimestampsPerUnitType", 
    "prestigePoints", 
    "totalAssistedPerUnitType", 
    "totalBattles", 
    "totalDamagePerUnitType", 
    "totalDeathsPerUnitType", 
    "totalPlatoonBattles", 
    "totalSoloBattles", 
    "totalSuperPlatoonBattles", 
    "vehicleCD", 
    "winsEfficiency"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.event_boards.event_boards_items.IComp7Controller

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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

### comp7.gui.event_boards.event_boards_items.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

### comp7.gui.event_boards.event_boards_items.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

### comp7.gui.event_boards.event_boards_items.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

### comp7.gui.event_boards.event_boards_items.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

### comp7.gui.event_boards.event_boards_items.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

### comp7.gui.event_boards.event_boards_items.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

### comp7.gui.event_boards.event_boards_items.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

### comp7.gui.event_boards.event_boards_items.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

### comp7.gui.event_boards.event_boards_items.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

### comp7.gui.event_boards.event_boards_items.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

### comp7.gui.event_boards.event_boards_items.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

### comp7.gui.event_boards.event_boards_items.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller", 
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

### comp7.gui.event_boards.event_boards_items.IItemsCache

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

### comp7.gui.event_boards.event_boards_items.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IItemsCache"
}

### comp7.gui.event_boards.event_boards_items.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IItemsCache", 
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

### comp7.gui.event_boards.event_boards_items.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IItemsCache", 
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

### comp7.gui.event_boards.event_boards_items.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IItemsCache"
}

### comp7.gui.event_boards.event_boards_items.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IItemsCache", 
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

### comp7.gui.event_boards.event_boards_items.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IItemsCache", 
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

### comp7.gui.event_boards.event_boards_items.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IItemsCache"
}

### comp7.gui.event_boards.event_boards_items.IPlayerProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_isDataStructureValid", 
    "fromRawData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.event_boards.event_boards_items.IPlayerProgression._isDataStructureValid

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IPlayerProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.IPlayerProgression.fromRawData

- Kind: method
- Signature: (cls, rawData, eventID, leaderboardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IPlayerProgression", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "rawData", 
      "eventID", 
      "leaderboardID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.LeaderBoard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CALCULATION_METHODS_EXPECTED_FIELDS", 
    "EXPECTED_FIELDS", 
    "EXPECTED_FIELDS_DATA", 
    "EXPECTED_FIELDS_META", 
    "EXPECTED_FIELDS_META_REWARDS", 
    "_LeaderBoard__isDataStructureValid", 
    "getExcelItems", 
    "getLastLeaderboardRecalculationTS", 
    "getLeaderboardID", 
    "getLeaderboardType", 
    "getNextLeaderboardRecalculationTS", 
    "getPageNumber", 
    "getPagesAmount", 
    "getRecalculationInterval", 
    "getRewards", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.event_boards.event_boards_items.LeaderBoard._LeaderBoard__isDataStructureValid

- Kind: method
- Signature: (self, rawData, infoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rawData", 
      "infoType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getExcelItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getLastLeaderboardRecalculationTS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getLeaderboardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getLeaderboardType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getNextLeaderboardRecalculationTS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getPageNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getPagesAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getRecalculationInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.LeaderBoard.setData

- Kind: method
- Signature: (self, rawData, leaderboardID, infoType, leaderboardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "rawData", 
      "leaderboardID", 
      "infoType", 
      "leaderboardType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items._dateStrToDatetime

- Kind: function
- Signature: (dateStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dateStr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/event_boards/event_boards_items.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.descriptor

- Kind: function
- Signature: (class_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "class_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.first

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

### comp7.gui.event_boards.event_boards_items.getComp7DossierStats

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "stats", 
      "archive", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.getPlayerDivisionByDvsnID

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

### comp7.gui.event_boards.event_boards_items.getRankEnumValue

- Kind: function
- Signature: (division)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "division"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_shared.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.isDataSchemaValid

- Kind: function
- Signature: (expectedFields, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "expectedFields", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.reprSlots

- Kind: function
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/helpers_common.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.event_boards.event_boards_items.viewvalues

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

- comp7.gui.event_boards.event_boards_items.AggregatedDailyData — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.AggregatedDailyData._AggregatedDailyData__getMaxAchievedRank (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.AggregatedDailyData — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.AggregatedDailyData._AggregatedDailyData__getMaxDayAndRating (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.AggregatedDailyData — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.BattleUnitTypeData — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard.getLastEliteUserPosition (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard.getLastEliteUserRating (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard.getRecordsCount (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard.setData (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard — INHERITS → gui.event_boards.event_boards_items.LeaderBoard (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression._Comp7PlayerProgression__getBusinessDate (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression._Comp7PlayerProgression__isPrimeHourBefore (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression._isDataStructureValid (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.getSeasonStats (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.getTop3SeasonVehicles (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.getVehicleSeasonStats (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.aggregatedDailyData (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.allDaysData (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.lastUpdateTime (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.todayIndex (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression — INHERITS → gui.event_boards.event_boards_items.IPlayerProgression (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.DailyData — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.DailyData._DailyData__getSortedTopDailyVehiclesCDs (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.DailyData — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.DailyVehicleData — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.IItemsCache — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IItemsCache — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IItemsCache.init (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IItemsCache — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IItemsCache — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IItemsCache.update (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IItemsCache — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IItemsCache — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IItemsCache.items (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IItemsCache — DECLARES_PROPERTY → comp7.gui.event_boards.event_boards_items.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.IPlayerProgression — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IPlayerProgression._isDataStructureValid (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IPlayerProgression — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.IPlayerProgression.fromRawData (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IPlayerProgression — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.LeaderBoard._LeaderBoard__isDataStructureValid (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.LeaderBoard.getExcelItems (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.LeaderBoard.getLastLeaderboardRecalculationTS (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.LeaderBoard.getLeaderboardID (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.LeaderBoard.getLeaderboardType (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.LeaderBoard.getNextLeaderboardRecalculationTS (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.LeaderBoard.getPageNumber (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.LeaderBoard.getPagesAmount (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.LeaderBoard.getRecalculationInterval (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.LeaderBoard.getRewards (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → comp7.gui.event_boards.event_boards_items.LeaderBoard.setData (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items — IMPORTS → datetime (Runtime module namespace reference)
- comp7.gui.event_boards.event_boards_items — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- comp7.gui.event_boards.event_boards_items — IMPORTS → math (Runtime module namespace reference)
- comp7.gui.event_boards.event_boards_items — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:53:51Z | runtime_introspection | Read-only REPL inventory: 116 symbols and 111 relationships.
