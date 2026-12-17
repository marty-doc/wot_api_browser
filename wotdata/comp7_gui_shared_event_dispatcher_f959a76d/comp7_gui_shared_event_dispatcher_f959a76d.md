# comp7.gui.shared.event_dispatcher runtime API

- Module: comp7.gui.shared.event_dispatcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:13Z
- Symbols: 199
- Resources: 0

## Runtime symbols

### comp7.gui.shared.event_dispatcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "IComp7Controller", 
    "IGuiLoader", 
    "IHangarSpaceSwitchController", 
    "IIngameTournamentController", 
    "INotificationWindowController", 
    "MetaRootViews", 
    "OptionalBlocks", 
    "R", 
    "Window", 
    "WindowNotificationCommand", 
    "_logger", 
    "absolute_import", 
    "checkSpaceAndShowShop", 
    "dependency", 
    "ifPrbNavigationEnabled", 
    "logging", 
    "showComp7AllRewardsSelectionWindow", 
    "showComp7BanWindow", 
    "showComp7InfoPage", 
    "showComp7IntroScreen", 
    "showComp7MetaRootTab", 
    "showComp7NoVehiclesScreen", 
    "showComp7OLSScreen", 
    "showComp7PrimeTimeWindow", 
    "showComp7PurchaseDialog", 
    "showComp7QualificationRewardsScreen", 
    "showComp7RanksRewardsScreen", 
    "showComp7SeasonStatisticsScreen", 
    "showComp7SeasonVehiclesStatisticsView", 
    "showComp7SelectedRewardsScreen", 
    "showComp7ShopPage", 
    "showComp7StylePreview", 
    "showComp7TokensRewardsScreen", 
    "showComp7VehicleBanWindow", 
    "showComp7VehiclePreview", 
    "showComp7WCIScreen", 
    "showComp7WeeklyQuestsRewardsSelectionWindow", 
    "showComp7WhatsNewScreen", 
    "showComp7YearlyRewardsScreen", 
    "showComp7YearlyRewardsSelectionWindow", 
    "showOlsInfoPage", 
    "showOlsOfferGiftsWindow", 
    "showTournamentInfoPage", 
    "showWciInfoPage", 
    "typing"
  ]
}

### comp7.gui.shared.event_dispatcher.IComp7Controller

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

### comp7.gui.shared.event_dispatcher.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

### comp7.gui.shared.event_dispatcher.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

### comp7.gui.shared.event_dispatcher.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

### comp7.gui.shared.event_dispatcher.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

### comp7.gui.shared.event_dispatcher.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

### comp7.gui.shared.event_dispatcher.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

### comp7.gui.shared.event_dispatcher.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

### comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

### comp7.gui.shared.event_dispatcher.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

### comp7.gui.shared.event_dispatcher.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

### comp7.gui.shared.event_dispatcher.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

### comp7.gui.shared.event_dispatcher.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

### comp7.gui.shared.event_dispatcher.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

### comp7.gui.shared.event_dispatcher.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

### comp7.gui.shared.event_dispatcher.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

### comp7.gui.shared.event_dispatcher.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

### comp7.gui.shared.event_dispatcher.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller", 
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

### comp7.gui.shared.event_dispatcher.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

### comp7.gui.shared.event_dispatcher.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

### comp7.gui.shared.event_dispatcher.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

### comp7.gui.shared.event_dispatcher.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

### comp7.gui.shared.event_dispatcher.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

### comp7.gui.shared.event_dispatcher.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

### comp7.gui.shared.event_dispatcher.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

### comp7.gui.shared.event_dispatcher.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

### comp7.gui.shared.event_dispatcher.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

### comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController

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

### comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController.hangarSpaceUpdate

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController", 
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

### comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController.lockHangarOverride

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController", 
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

### comp7.gui.shared.event_dispatcher.IIngameTournamentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getCurrentShowmatch", 
    "getIsIntroSeen", 
    "getNextShowmatch", 
    "getOfferGiftsToken", 
    "getTokenStoreOpeningTime", 
    "getTournamentShowmatchPeriod", 
    "getTournamentState", 
    "isTournamentAvailable", 
    "onTournamentEntryPointUpdated", 
    "onTournamentWGCGDataUpdated", 
    "openOfferGifts", 
    "openShop", 
    "requestTournamentWGCGData", 
    "setIsIntroSeen"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.getCurrentShowmatch

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.getIsIntroSeen

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.getNextShowmatch

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.getOfferGiftsToken

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.getTokenStoreOpeningTime

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.getTournamentShowmatchPeriod

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.getTournamentState

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.isTournamentAvailable

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.openOfferGifts

- Kind: method
- Signature: (self, tournamentType, overrideOnBackCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tournamentType", 
      "overrideOnBackCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.openShop

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.requestTournamentWGCGData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.setIsIntroSeen

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.INotificationWindowController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController"
}

### comp7.gui.shared.event_dispatcher.INotificationWindowController.append

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.INotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.INotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.INotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.INotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.INotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.INotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.INotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.INotificationWindowController.postponedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController"
}

### comp7.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fireReleased"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.INotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.MetaRootViews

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

### comp7.gui.shared.event_dispatcher.OptionalBlocks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "BUYING_PANEL", 
    "CLOSE_BUTTON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.shared.event_dispatcher.Window

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "_Window__attachToContent", 
    "_Window__attachToDecorator", 
    "_Window__detachFromContent", 
    "_Window__detachFromDecorator", 
    "_Window__em", 
    "_Window__isFocused", 
    "_Window__isReady", 
    "_Window__isShown", 
    "_Window__onContentStatusChanged", 
    "_Window__onDecoratorStatusChanged", 
    "_Window__showingStatus", 
    "_Window__windowStatus", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cPositionChanged", 
    "_cReady", 
    "_cResized", 
    "_cShowingStatusChanged", 
    "_cWindowStatusChanged", 
    "_finalize", 
    "_getDecoratorViewModel", 
    "_initialize", 
    "_onContentReady", 
    "_onContentReleased", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onFocus", 
    "_onHidden", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "canBeClosed", 
    "checkWindowFlags", 
    "content", 
    "decorator", 
    "destroy", 
    "getName", 
    "globalPosition", 
    "hide", 
    "isFocused", 
    "isHidden", 
    "isModal", 
    "isReady", 
    "layer", 
    "load", 
    "modalityFlag", 
    "onFocusChanged", 
    "onPositionChanged", 
    "onReady", 
    "onShowingStatusChanged", 
    "onSizeChanged", 
    "onStatusChanged", 
    "parent", 
    "position", 
    "reload", 
    "resetLayer", 
    "setContent", 
    "setDecorator", 
    "setLayer", 
    "setParent", 
    "show", 
    "showingStatus", 
    "size", 
    "stateFlag", 
    "tryFocus", 
    "typeFlag", 
    "uniqueID", 
    "windowFlags", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### comp7.gui.shared.event_dispatcher.Window._Window__attachToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._Window__attachToDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._Window__detachFromContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._Window__detachFromDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._Window__onContentStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._Window__onDecoratorStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._cPositionChanged

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._cResized

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._cWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._getDecoratorViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._onContentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._onContentReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window.checkWindowFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

### comp7.gui.shared.event_dispatcher.Window.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

### comp7.gui.shared.event_dispatcher.Window.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window.globalPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

### comp7.gui.shared.event_dispatcher.Window.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

### comp7.gui.shared.event_dispatcher.Window.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window.isModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

### comp7.gui.shared.event_dispatcher.Window.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

### comp7.gui.shared.event_dispatcher.Window.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window.modalityFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

### comp7.gui.shared.event_dispatcher.Window.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

### comp7.gui.shared.event_dispatcher.Window.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

### comp7.gui.shared.event_dispatcher.Window.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window.resetLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window.setContent

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window.setDecorator

- Kind: method
- Signature: (self, decorator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "decorator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window.setLayer

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window.setParent

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focus"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

### comp7.gui.shared.event_dispatcher.Window.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

### comp7.gui.shared.event_dispatcher.Window.stateFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

### comp7.gui.shared.event_dispatcher.Window.tryFocus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.Window.typeFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

### comp7.gui.shared.event_dispatcher.Window.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

### comp7.gui.shared.event_dispatcher.Window.windowFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

### comp7.gui.shared.event_dispatcher.Window.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

### comp7.gui.shared.event_dispatcher.WindowNotificationCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_WindowNotificationCommand__window", 
    "execute", 
    "fini", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

### comp7.gui.shared.event_dispatcher.WindowNotificationCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.WindowNotificationCommand.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.WindowNotificationCommand.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.event_dispatcher.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher._logger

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

### comp7.gui.shared.event_dispatcher.checkSpaceAndShowShop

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

### comp7.gui.shared.event_dispatcher.ifPrbNavigationEnabled

- Kind: function
- Signature: (callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_dispatcher.py", 
    "first_line": 656, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.showComp7AllRewardsSelectionWindow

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

### comp7.gui.shared.event_dispatcher.showComp7BanWindow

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

### comp7.gui.shared.event_dispatcher.showComp7InfoPage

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
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.showComp7IntroScreen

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
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.showComp7MetaRootTab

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

### comp7.gui.shared.event_dispatcher.showComp7NoVehiclesScreen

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
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.showComp7OLSScreen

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
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.showComp7PrimeTimeWindow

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
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.showComp7PurchaseDialog

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "productCode", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/shared/event_dispatcher.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.showComp7QualificationRewardsScreen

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

### comp7.gui.shared.event_dispatcher.showComp7RanksRewardsScreen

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

### comp7.gui.shared.event_dispatcher.showComp7SeasonStatisticsScreen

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

### comp7.gui.shared.event_dispatcher.showComp7SeasonVehiclesStatisticsView

- Kind: function
- Signature: (closeCallback=, vehicleCD=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "closeCallback", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/shared/event_dispatcher.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.showComp7SelectedRewardsScreen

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

### comp7.gui.shared.event_dispatcher.showComp7ShopPage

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

### comp7.gui.shared.event_dispatcher.showComp7StylePreview

- Kind: function
- Signature: (vehCD, style, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehCD", 
      "style"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/shared/event_dispatcher.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.gui.shared.event_dispatcher.showComp7TokensRewardsScreen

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

### comp7.gui.shared.event_dispatcher.showComp7VehicleBanWindow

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
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.showComp7VehiclePreview

- Kind: function
- Signature: (vehCD, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehCD"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/shared/event_dispatcher.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.gui.shared.event_dispatcher.showComp7WCIScreen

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
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.showComp7WeeklyQuestsRewardsSelectionWindow

- Kind: function
- Signature: (category=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/shared/event_dispatcher.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.showComp7WhatsNewScreen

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

### comp7.gui.shared.event_dispatcher.showComp7YearlyRewardsScreen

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

### comp7.gui.shared.event_dispatcher.showComp7YearlyRewardsSelectionWindow

- Kind: function
- Signature: (category=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/shared/event_dispatcher.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.showOlsInfoPage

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
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.showOlsOfferGiftsWindow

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

### comp7.gui.shared.event_dispatcher.showTournamentInfoPage

- Kind: function
- Signature: (infoPageKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "infoPageKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/shared/event_dispatcher.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.event_dispatcher.showWciInfoPage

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
    "first_line": 276, 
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

- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.IGuiLoader — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IGuiLoader.fini (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IGuiLoader — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IGuiLoader.init (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IGuiLoader.formatters (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IGuiLoader.layoutManager (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IGuiLoader.resourceManager (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IGuiLoader.scale (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IGuiLoader.systemLocale (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IGuiLoader.tutorial (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IGuiLoader.uiLogger (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.IGuiLoader.windowsManager (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IIngameTournamentController.getCurrentShowmatch (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IIngameTournamentController.getIsIntroSeen (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IIngameTournamentController.getNextShowmatch (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IIngameTournamentController.getOfferGiftsToken (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IIngameTournamentController.getTokenStoreOpeningTime (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IIngameTournamentController.getTournamentShowmatchPeriod (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IIngameTournamentController.getTournamentState (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IIngameTournamentController.isTournamentAvailable (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IIngameTournamentController.openOfferGifts (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IIngameTournamentController.openShop (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IIngameTournamentController.requestTournamentWGCGData (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.IIngameTournamentController.setIsIntroSeen (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.INotificationWindowController.append (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.INotificationWindowController.clear (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.INotificationWindowController.hasLock (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.INotificationWindowController.hasWindow (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.INotificationWindowController.isEnabled (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.INotificationWindowController.isExecuting (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.INotificationWindowController.lock (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.INotificationWindowController.postponeActive (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.INotificationWindowController.unlock (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.INotificationWindowController.postponedCount (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.INotificationWindowController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.MetaRootViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.OptionalBlocks — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.WindowNotificationCommand.execute (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.WindowNotificationCommand.fini (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.WindowNotificationCommand.init (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.WindowNotificationCommand — INHERITS → gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._Window__attachToContent (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._Window__attachToDecorator (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._Window__detachFromContent (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._Window__detachFromDecorator (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._Window__onContentStatusChanged (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._cFini (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._cFocusChanged (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._cInit (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._cPositionChanged (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._cReady (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._cResized (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._cShowingStatusChanged (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._cWindowStatusChanged (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._finalize (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._getDecoratorViewModel (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._initialize (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._onContentReady (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._onContentReleased (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._onDecoratorReady (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._onDecoratorReleased (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._onFocus (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._onHidden (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._onReady (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._onShown (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window._swapShowingStates (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window.canBeClosed (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window.checkWindowFlags (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window.destroy (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window.getName (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window.hide (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window.isHidden (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window.isModal (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window.load (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window.reload (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window.resetLayer (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window.setContent (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window.setDecorator (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window.setLayer (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window.setParent (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window.show (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_METHOD → comp7.gui.shared.event_dispatcher.Window.tryFocus (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.Window.content (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.Window.decorator (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.Window.globalPosition (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.Window.isFocused (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.Window.isReady (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.Window.layer (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.Window.modalityFlag (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.Window.parent (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.Window.position (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.Window.showingStatus (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.Window.size (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.Window.stateFlag (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.Window.typeFlag (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.Window.uniqueID (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.Window.windowFlags (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → comp7.gui.shared.event_dispatcher.Window.windowStatus (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.shared.event_dispatcher — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.shared.event_dispatcher — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.shared.event_dispatcher — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:13Z | runtime_introspection | Read-only REPL inventory: 199 symbols and 172 relationships.
