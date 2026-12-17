# comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers runtime API

- Module: comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:05Z
- Symbols: 132
- Resources: 0

## Runtime symbols

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Comp7LobbyFooter", 
    "Comp7LobbyHeader", 
    "Comp7LobbyHeaderHelper", 
    "DefaultLobbyHeaderHelper", 
    "IComp7Controller", 
    "IPlatoonController", 
    "PRE_QUEUE_RESTRICTION", 
    "R", 
    "absolute_import", 
    "dependency", 
    "getComp7FightBtnTooltipData", 
    "int2roman", 
    "typing"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyFooter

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
    "_initChildren"
  ], 
  "bases": [
    "gui.impl.lobby.page.lobby_footer.LobbyFooter"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyFooter._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyFooter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/page/lobby_footer.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeader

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
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.page.lobby_header.LobbyHeader"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeader._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/page/lobby_header.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7LobbyHeaderHelper__comp7Controller", 
    "_Comp7LobbyHeaderHelper__platoonController", 
    "_getDisabledFightTooltipData", 
    "_getOutSquadTooltipData", 
    "getFooterType", 
    "getHeaderType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper._getOutSquadTooltipData

- Kind: method
- Signature: (cls, prbValidation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prbValidation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper.getFooterType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper.getHeaderType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_IN_SQUAD_TOOLTIP_KEY", 
    "_OUT_SQUAD_TOOLTIP_KEY", 
    "_getCommonFightTooltipData", 
    "_getDisabledFightTooltipData", 
    "_getInSquadTooltipData", 
    "_getLobbyHeaderSuitableTypes", 
    "_getOutSquadTooltipData", 
    "getFightControlTooltipData", 
    "getFooterType", 
    "getHeaderType", 
    "getSquadControlTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getCommonFightTooltipData

- Kind: method
- Signature: (cls, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getInSquadTooltipData

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getOutSquadTooltipData

- Kind: method
- Signature: (cls, prbValidation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prbValidation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFightControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad, isFightBtnDisabled, isNavigationEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad", 
      "isFightBtnDisabled", 
      "isNavigationEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFooterType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getHeaderType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getSquadControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller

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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController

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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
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

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.PRE_QUEUE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BAN_IS_SET", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_NO_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MODE_IS_IN_PREANNOUNCE", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "MODE_SEASON_ENDED", 
    "QUALIFICATION_RESULTS_PROCESSING", 
    "UNDEFINED", 
    "VEHICLE_LIMITS", 
    "VEHICLE_WILL_BE_UNLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.getComp7FightBtnTooltipData

- Kind: function
- Signature: (result, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "result", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/header/helpers/fight_btn_tooltips.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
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

- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyFooter — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyFooter._initChildren (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyFooter — INHERITS → gui.impl.lobby.page.lobby_footer.LobbyFooter (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper.getFooterType (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeader — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeader._getChildComponents (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LobbyHeader — INHERITS → gui.impl.lobby.page.lobby_header.LobbyHeader (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getCommonFightTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getInSquadTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFightControlTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFooterType (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getSquadControlTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.canStartSearch (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.cancelSearch (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.createPlatoon (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.destroyUI (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getChannelController (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getFunctionalState (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPermissions (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPopoverParams (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPrbEntity (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getQueueType (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getSquadManStates (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInCoolDown (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInPlatoon (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInQueue (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInSearch (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.leavePlatoon (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.setPopoverParams (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.startSearch (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.PRE_QUEUE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:05Z | runtime_introspection | Read-only REPL inventory: 132 symbols and 132 relationships.
