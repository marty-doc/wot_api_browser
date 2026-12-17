# comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view runtime API

- Module: comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:37Z
- Symbols: 94
- Resources: 0

## Runtime symbols

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Comp7CoreModifiersDataProvider", 
    "Comp7CoreModifiersTooltipView", 
    "Comp7CoreSubModifiers", 
    "IComp7Controller", 
    "ModifiersDomainTooltipView", 
    "ModifiersTooltipModel", 
    "R", 
    "SubModeModifiers", 
    "absolute_import", 
    "dependency", 
    "packModifierModel"
  ]
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_domain", 
    "_readClientDomain", 
    "isHiddenModifier"
  ], 
  "bases": [
    "battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider"
  ]
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider._readClientDomain

- Kind: method
- Signature: (self, modifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modifier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/comp7_core_helpers/comp7_core_modifiers_data_provider.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider.isHiddenModifier

- Kind: method
- Signature: (cls, mod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mod"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/comp7_core_helpers/comp7_core_modifiers_data_provider.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7CoreModifiersTooltipView__comp7Controller", 
    "_Comp7CoreModifiersTooltipView__subModesProvider", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_invalidateSubModes", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView"
  ]
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView._invalidateSubModes

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/tooltips/comp7_core_modifiers_tooltip_view.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView.getModifiersDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/tooltips/comp7_core_modifiers_tooltip_view.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreSubModifiers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Comp7CoreSubModifiers__subModesProviders", 
    "providers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreSubModifiers.providers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreSubModifiers"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller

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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller", 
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

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ModifiersDomainTooltipView__invalidateModifiers", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_invalidateSubModes", 
    "_modifiersDomain", 
    "_onLoading", 
    "getModifiersDataProvider", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView._ModifiersDomainTooltipView__invalidateModifiers

- Kind: method
- Signature: (self, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modifiers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/tooltips/modifiers_domain_tooltip_view.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/tooltips/modifiers_domain_tooltip_view.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView._invalidateSubModes

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/tooltips/modifiers_domain_tooltip_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/tooltips/modifiers_domain_tooltip_view.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView.getModifiersDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/tooltips/modifiers_domain_tooltip_view.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView"
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getModifiers", 
    "getModifiersDomain", 
    "getModifiersType", 
    "getSubModesModifiers", 
    "getSubModesModifiersType", 
    "setModifiers", 
    "setModifiersDomain", 
    "setSubModesModifiers"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/gen/view_models/views/lobby/tooltips/modifiers_tooltip/modifiers_tooltip_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/gen/view_models/views/lobby/tooltips/modifiers_tooltip/modifiers_tooltip_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getModifiersDomain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/gen/view_models/views/lobby/tooltips/modifiers_tooltip/modifiers_tooltip_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getModifiersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/gen/view_models/views/lobby/tooltips/modifiers_tooltip/modifiers_tooltip_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getSubModesModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/gen/view_models/views/lobby/tooltips/modifiers_tooltip/modifiers_tooltip_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getSubModesModifiersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/gen/view_models/views/lobby/tooltips/modifiers_tooltip/modifiers_tooltip_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.setModifiers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/gen/view_models/views/lobby/tooltips/modifiers_tooltip/modifiers_tooltip_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.setModifiersDomain

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/gen/view_models/views/lobby/tooltips/modifiers_tooltip/modifiers_tooltip_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.setSubModesModifiers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/gen/view_models/views/lobby/tooltips/modifiers_tooltip/modifiers_tooltip_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getModeName", 
    "getModifiers", 
    "getModifiersType", 
    "setModeName", 
    "setModifiers"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/gen/view_models/views/lobby/tooltips/modifiers_tooltip/sub_mode_modifiers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.getModeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/gen/view_models/views/lobby/tooltips/modifiers_tooltip/sub_mode_modifiers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.getModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/gen/view_models/views/lobby/tooltips/modifiers_tooltip/sub_mode_modifiers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.getModifiersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/gen/view_models/views/lobby/tooltips/modifiers_tooltip/sub_mode_modifiers.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.setModeName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/gen/view_models/views/lobby/tooltips/modifiers_tooltip/sub_mode_modifiers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.setModifiers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/gen/view_models/views/lobby/tooltips/modifiers_tooltip/sub_mode_modifiers.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.packModifierModel

- Kind: function
- Signature: (modifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "modifier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/feature/helpers.py", 
    "first_line": 16, 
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

- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider._readClientDomain (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider.isHiddenModifier (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersDataProvider — INHERITS → battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider (Runtime class __bases__)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView._invalidateSubModes (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView.getModifiersDataProvider (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreModifiersTooltipView — INHERITS → battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView (Runtime class __bases__)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreSubModifiers — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreSubModifiers.providers (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.Comp7CoreSubModifiers — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getViewData (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.banDuration (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.bans (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isBanned (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isElite (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.isOffline (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.progression (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.rating (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.subModes (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView._ModifiersDomainTooltipView__invalidateModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView._finalize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView._invalidateSubModes (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView._onLoading (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView.getModifiersDataProvider (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView.viewModel (Runtime property descriptor)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersDomainTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel._initialize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getModifiersDomain (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getModifiersType (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getSubModesModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.getSubModesModifiersType (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.setModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.setModifiersDomain (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel.setSubModesModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.ModifiersTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers._initialize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.getModeName (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.getModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.getModifiersType (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.setModeName (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers — DECLARES_METHOD → comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers.setModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view.SubModeModifiers — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_core.gui.impl.lobby.tooltips.comp7_core_modifiers_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:37Z | runtime_introspection | Read-only REPL inventory: 94 symbols and 94 relationships.
