# comp7.gui.impl.lobby.tank_setup.ammunition_panel runtime API

- Module: comp7.gui.impl.lobby.tank_setup.ammunition_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:42Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.tank_setup.ammunition_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "COMP7_TOOLTIPS", 
    "Comp7AmmunitionPanelView", 
    "HangarAmmunitionPanelView", 
    "IComp7Controller", 
    "R", 
    "absolute_import", 
    "createTooltipData", 
    "dependency", 
    "g_currentVehicle"
  ]
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.BackportTooltipWindow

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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.COMP7_TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_CALENDAR_DAY_INFO", 
    "COMP7_GIFT_TOKEN", 
    "COMP7_LOBBY_SET", 
    "COMP7_ROLE_SKILL_LOBBY_TOOLTIP", 
    "COMP7_SELECTABLE_REWARD", 
    "COMP7_SELECTOR_INFO", 
    "COMP7_SELECTOR_UNAVAILABLE_INFO", 
    "TOURNAMENT_COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "TRAINING_COMP7_BATTLE_RESULTS_RATING_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_Comp7AmmunitionPanelView__comp7Controller", 
    "_Comp7AmmunitionPanelView__getCurrentVehicleRoleEquipmentKey", 
    "_Comp7AmmunitionPanelView__getCurrentVehicleRoleSkill", 
    "_Comp7AmmunitionPanelView__getCurrentVehicleRoleSkillLevel", 
    "_Comp7AmmunitionPanelView__getVehicle", 
    "_Comp7AmmunitionPanelView__updateRoleSkillSlot", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_updateViewModel", 
    "createToolTip"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView"
  ]
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView._Comp7AmmunitionPanelView__getCurrentVehicleRoleEquipmentKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tank_setup/ammunition_panel.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView._Comp7AmmunitionPanelView__getCurrentVehicleRoleSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tank_setup/ammunition_panel.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView._Comp7AmmunitionPanelView__getCurrentVehicleRoleSkillLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tank_setup/ammunition_panel.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView._Comp7AmmunitionPanelView__getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tank_setup/ammunition_panel.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView._Comp7AmmunitionPanelView__updateRoleSkillSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tank_setup/ammunition_panel.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tank_setup/ammunition_panel.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tank_setup/ammunition_panel.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tank_setup/ammunition_panel.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_HangarAmmunitionPanelView__onEscKeyDown", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_onChangeSetupIndex", 
    "_onPanelSectionSelected", 
    "_removeListeners", 
    "_settingsCore", 
    "_updateView", 
    "_updateViewModel", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
  ]
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView._HangarAmmunitionPanelView__onEscKeyDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView._onChangeSetupIndex

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView._onPanelSectionSelected

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView._updateView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller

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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller"
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller"
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller"
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller"
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller"
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller"
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller"
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller"
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller"
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller"
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller"
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller"
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller"
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller"
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller"
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller"
}

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller", 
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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.createTooltipData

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

### comp7.gui.impl.lobby.tank_setup.ammunition_panel.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.impl.lobby.tank_setup.ammunition_panel.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.COMP7_TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView._Comp7AmmunitionPanelView__getCurrentVehicleRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView._Comp7AmmunitionPanelView__getCurrentVehicleRoleSkill (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView._Comp7AmmunitionPanelView__getCurrentVehicleRoleSkillLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView._Comp7AmmunitionPanelView__getVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView._Comp7AmmunitionPanelView__updateRoleSkillSlot (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView._updateViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.Comp7AmmunitionPanelView — INHERITS → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView (Runtime class __bases__)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView._HangarAmmunitionPanelView__onEscKeyDown (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView._addListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView._onChangeSetupIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView._onPanelSectionSelected (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView._removeListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView._updateView (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView._updateViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView.update (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.HangarAmmunitionPanelView — INHERITS → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView (Runtime class __bases__)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- comp7.gui.impl.lobby.tank_setup.ammunition_panel — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:42Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 83 relationships.
