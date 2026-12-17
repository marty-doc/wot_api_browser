# comp7.gui.impl.lobby.meta_view.pages.leaderboard_page runtime API

- Module: comp7.gui.impl.lobby.meta_view.pages.leaderboard_page
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:26Z
- Symbols: 175
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BackportContextMenuWindow", 
    "BigWorld", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "FifthRankTooltip", 
    "IComp7Controller", 
    "IConnectionManager", 
    "LastUpdateTooltip", 
    "LeaderboardModel", 
    "LeaderboardPage", 
    "MetaRootViews", 
    "PageSubModelPresenter", 
    "R", 
    "Rank", 
    "SixthRankTooltip", 
    "State", 
    "TableRecordModel", 
    "_LoadingStateManager", 
    "_getBackportContextMenuData", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "args2params", 
    "createContextMenuData", 
    "dependency", 
    "logging", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.BackportContextMenuWindow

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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.BackportContextMenuWindow", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.BackportContextMenuWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.BackportContextMenuWindow", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.BackportContextMenuWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.BackportContextMenuWindow", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.CONTEXT_MENU_HANDLER_TYPE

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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.FifthRankTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_FifthRankTooltip__comp7Controller", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.FifthRankTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.FifthRankTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/fifth_rank_tooltip.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.FifthRankTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.FifthRankTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller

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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager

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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LastUpdateTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_LastUpdateTooltip__comp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LastUpdateTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LastUpdateTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "description", 
      "updateTime"
    ], 
    "code_flags": 16463, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/last_update_tooltip.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LastUpdateTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LastUpdateTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "DEFAULT_POSITION", 
    "PAGE_SIZE", 
    "_initialize", 
    "getFrom", 
    "getIsLoading", 
    "getItems", 
    "getItemsType", 
    "getLastBestUserPosition", 
    "getLeaderboardUpdateTimestamp", 
    "getOwnSpaID", 
    "getPersonalBattlesCount", 
    "getPersonalPosition", 
    "getPersonalScore", 
    "getRecordsCount", 
    "getState", 
    "getTableRecords", 
    "getTopPercentage", 
    "onRefresh", 
    "setFrom", 
    "setIsLoading", 
    "setItems", 
    "setLastBestUserPosition", 
    "setLeaderboardUpdateTimestamp", 
    "setOwnSpaID", 
    "setPersonalBattlesCount", 
    "setPersonalPosition", 
    "setPersonalScore", 
    "setRecordsCount", 
    "setState", 
    "setTopPercentage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getIsLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getLastBestUserPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getLeaderboardUpdateTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getOwnSpaID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getPersonalBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getPersonalPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getPersonalScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getRecordsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getTopPercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setFrom

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setIsLoading

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setLastBestUserPosition

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setLeaderboardUpdateTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setOwnSpaID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setPersonalBattlesCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setPersonalPosition

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setPersonalScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setRecordsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setTopPercentage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_LeaderboardPage__comp7Controller", 
    "_LeaderboardPage__connectionMgr", 
    "_LeaderboardPage__elitePosition", 
    "_LeaderboardPage__getRecordModel", 
    "_LeaderboardPage__getTableRecords", 
    "_LeaderboardPage__isResultExpected", 
    "_LeaderboardPage__lastUpdateTime", 
    "_LeaderboardPage__loadingStateManager", 
    "_LeaderboardPage__onRanksConfigChanged", 
    "_LeaderboardPage__onRefresh", 
    "_LeaderboardPage__requestRecords", 
    "_LeaderboardPage__requestedPageData", 
    "_LeaderboardPage__updateCommonRemoteData", 
    "_LeaderboardPage__updateData", 
    "_LeaderboardPage__updatePersonalData", 
    "_LeaderboardPage__updateRecords", 
    "_getEvents", 
    "createContextMenu", 
    "createToolTipContent", 
    "finalize", 
    "initialize", 
    "pageId", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__getRecordModel

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/leaderboard_page.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__getTableRecords

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__isResultExpected

- Kind: method
- Signature: (self, generation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "generation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/leaderboard_page.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__onRanksConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/leaderboard_page.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__onRefresh

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/leaderboard_page.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__requestRecords

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__updateCommonRemoteData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/leaderboard_page.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__updatePersonalData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage", 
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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__updateRecords

- Kind: method
- Signature: (self, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "records"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/leaderboard_page.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/leaderboard_page.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/leaderboard_page.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/leaderboard_page.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/leaderboard_page.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage.initialize

- Kind: method
- Signature: (self, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/leaderboard_page.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage.pageId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.MetaRootViews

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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.PageSubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "pageId"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.PageSubModelPresenter.pageId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.PageSubModelPresenter"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.Rank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FIFTH", 
    "FIRST", 
    "FOURTH", 
    "SECOND", 
    "SIXTH", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.SixthRankTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.SixthRankTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.SixthRankTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/sixth_rank_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.SixthRankTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.SixthRankTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ERROR", 
    "INITIAL", 
    "SUCCESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getBattlesCount", 
    "getClanTag", 
    "getClanTagColor", 
    "getPosition", 
    "getRank", 
    "getScore", 
    "getSpaID", 
    "getUserName", 
    "setBattlesCount", 
    "setClanTag", 
    "setClanTagColor", 
    "setPosition", 
    "setRank", 
    "setScore", 
    "setSpaID", 
    "setUserName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.getClanTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.getClanTagColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.getPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.getScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.getSpaID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.setBattlesCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.setClanTag

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.setClanTagColor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.setPosition

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.setRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.setScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.setSpaID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_LoadingStateManager__ERRORS_KEY", 
    "_LoadingStateManager__REQUESTS_COUNT_KEY", 
    "_LoadingStateManager__generation", 
    "_LoadingStateManager__makeNewChainBlock", 
    "finishRequest", 
    "isValidGeneration", 
    "startRequest"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager._LoadingStateManager__makeNewChainBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/leaderboard_page.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager.finishRequest

- Kind: method
- Signature: (self, chainMark, isSuccessfull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chainMark", 
      "isSuccessfull"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/leaderboard_page.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager.isValidGeneration

- Kind: method
- Signature: (self, generation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "generation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/leaderboard_page.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager.startRequest

- Kind: method
- Signature: (self, chainMark)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chainMark"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/leaderboard_page.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._getBackportContextMenuData

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/leaderboard_page.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._logger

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

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.createContextMenuData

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.BackportContextMenuWindow — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.BackportContextMenuWindow — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.BackportContextMenuWindow._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.BackportContextMenuWindow — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.BackportContextMenuWindow._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.BackportContextMenuWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.CONTEXT_MENU_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.FifthRankTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.FifthRankTooltip._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.FifthRankTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.FifthRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.FifthRankTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.disconnect (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.initiateConnection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.isConnected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.isDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.isStandalone (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.setLastLogin (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.areaID (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.availableHosts (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.connectionMethod (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.databaseID (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.lastLoginName (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.loginName (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.peripheryID (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.serverUserName (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager.url (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LastUpdateTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LastUpdateTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LastUpdateTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LastUpdateTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LastUpdateTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getFrom (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getIsLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getItemsType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getLastBestUserPosition (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getLeaderboardUpdateTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getOwnSpaID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getPersonalBattlesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getPersonalPosition (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getPersonalScore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getRecordsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.getTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setFrom (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setIsLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setLastBestUserPosition (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setLeaderboardUpdateTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setOwnSpaID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setPersonalBattlesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setPersonalPosition (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setPersonalScore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setRecordsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel.setTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__getRecordModel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__getTableRecords (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__isResultExpected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__onRanksConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__onRefresh (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__requestRecords (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__updateCommonRemoteData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__updatePersonalData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._LeaderboardPage__updateRecords (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.LeaderboardPage — INHERITS → comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.MetaRootViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.PageSubModelPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.PageSubModelPresenter.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.PageSubModelPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.Rank — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.SixthRankTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.SixthRankTooltip._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.SixthRankTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.SixthRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.SixthRankTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.State — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.getBattlesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.getClanTag (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.getClanTagColor (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.getPosition (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.getRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.getScore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.getSpaID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.getUserName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.setBattlesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.setClanTag (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.setClanTagColor (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.setPosition (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.setScore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.setSpaID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel.setUserName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page.TableRecordModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager._LoadingStateManager__makeNewChainBlock (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager.finishRequest (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager.isValidGeneration (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager.startRequest (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page._LoadingStateManager — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page — IMPORTS → BigWorld (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page — IMPORTS → adisp (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.leaderboard_page — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:26Z | runtime_introspection | Read-only REPL inventory: 175 symbols and 177 relationships.
