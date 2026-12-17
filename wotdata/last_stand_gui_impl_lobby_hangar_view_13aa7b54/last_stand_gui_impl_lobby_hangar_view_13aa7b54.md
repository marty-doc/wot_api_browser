# last_stand.gui.impl.lobby.hangar_view runtime API

- Module: last_stand.gui.impl.lobby.hangar_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:00:32Z
- Symbols: 456
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.hangar_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "AccountStyles", 
    "BattleResultView", 
    "DifficultyView", 
    "ExtendedTextTooltip", 
    "HANGAR_KEY_BINDINGS", 
    "HANGAR_SOUND_SETTINGS", 
    "HANGAR_VIEW_SETTINGS", 
    "HangarSettingsModel", 
    "HangarView", 
    "HangarViewModel", 
    "HangarWindow", 
    "IDifficultyLevelController", 
    "IGuiLoader", 
    "IHangarSpace", 
    "ILSController", 
    "INotificationWindowController", 
    "IRoutableView", 
    "ISettingsCore", 
    "KeyBindingsModel", 
    "LSBattleCarouselFilter", 
    "LSCrewPresenter", 
    "LSVehicleInventoryPresenter", 
    "LSVehicleParamsPresenter", 
    "LSVehiclesDailyPresenter", 
    "LSVehiclesFilterComponent", 
    "LSVehiclesStatisticsPresenter", 
    "LastStandLoadoutPresenter", 
    "LootboxEntryPointPresenter", 
    "MainMenuPresenter", 
    "OptionalDevicesAssistantPresenter", 
    "ParallaxView", 
    "R", 
    "SettingsPresenter", 
    "SubstateRouter", 
    "SwitcherPresenter", 
    "VehicleFiltersDataProvider", 
    "VehicleMenuPresenter", 
    "VehiclePlaylistsPresenter", 
    "VehiclesInfoPresenter", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowStatus", 
    "_logger", 
    "absolute_import", 
    "app_getter", 
    "dependency", 
    "events", 
    "g_clientUpdateManager", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "getLobbyStateMachine", 
    "getSharedMenuItems", 
    "logging", 
    "showInfoPage", 
    "showLobbyMenu", 
    "showNarrationWindowView", 
    "typing"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.AccountStyles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_AccountStyles__onCacheResync", 
    "_AccountStyles__updateCriteria", 
    "_customizationService", 
    "_itemsCache", 
    "criteria", 
    "destroy", 
    "initialize", 
    "recalculate", 
    "vehiclesWith3DStyles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.AccountStyles._AccountStyles__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.AccountStyles", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.AccountStyles._AccountStyles__updateCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.AccountStyles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.AccountStyles.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.AccountStyles"
}

### last_stand.gui.impl.lobby.hangar_view.AccountStyles.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.AccountStyles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.AccountStyles.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.AccountStyles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.AccountStyles.recalculate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.AccountStyles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.AccountStyles.vehiclesWith3DStyles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.AccountStyles"
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "_BattleResultView__arenaUniqueID", 
    "_BattleResultView__bonusCache", 
    "_BattleResultView__checkLootBox", 
    "_BattleResultView__fillCommonInfo", 
    "_BattleResultView__fillPlayerInfo", 
    "_BattleResultView__fillRewardsInfo", 
    "_BattleResultView__fillViewModel", 
    "_BattleResultView__filterBonuses", 
    "_BattleResultView__geProgressPointsCountFromTokens", 
    "_BattleResultView__getCreditsBonus", 
    "_BattleResultView__getDailyProgressPoints", 
    "_BattleResultView__getLeaderboardPosition", 
    "_BattleResultView__getPersonalVO", 
    "_BattleResultView__getProgressPointsBonus", 
    "_BattleResultView__getQuestBonuses", 
    "_BattleResultView__idGen", 
    "_BattleResultView__playVoiceover", 
    "_BattleResultView__tooltipCtx", 
    "_MAX_BONUSES_IN_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "_subscribe", 
    "_unsubscribe", 
    "battleResults", 
    "createContextMenu", 
    "createToolTip", 
    "createToolTipContent", 
    "eventBattlesController", 
    "itemsCache", 
    "lobbyContext", 
    "lsArtifactsCtrl", 
    "lsCtrl", 
    "lsDifficultyMissionsCtrl", 
    "questsCache", 
    "settingsCore", 
    "viewModel"
  ], 
  "bases": [
    "last_stand.gui.impl.lobby.base_view.BaseView"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__checkLootBox

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__fillCommonInfo

- Kind: method
- Signature: (self, model, totalVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "totalVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__fillPlayerInfo

- Kind: method
- Signature: (self, playerInfo, totalVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerInfo", 
      "totalVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__fillRewardsInfo

- Kind: method
- Signature: (self, model, totalVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "totalVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__filterBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonuses", 
      "exclude"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__geProgressPointsCountFromTokens

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getCreditsBonus

- Kind: method
- Signature: (self, credits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "credits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getDailyProgressPoints

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getLeaderboardPosition

- Kind: method
- Signature: (self, players, personal, field)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "players", 
      "personal", 
      "field"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getPersonalVO

- Kind: method
- Signature: (self, totalVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getProgressPointsBonus

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getQuestBonuses

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__playVoiceover

- Kind: method
- Signature: (self, totalVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/battle_result_view.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.BattleResultView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_DifficultyView__fillViewModel", 
    "_DifficultyView__onSwitchLevel", 
    "_DifficultyView__onUpdateDifficultyLevelsViewState", 
    "_DifficultyView__select", 
    "_DifficultyView__selectLevel", 
    "_DifficultyView__updateLevelStatus", 
    "_DifficultyView__updateMissionsStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_difficultyCtrl", 
    "_onLoading", 
    "_platoonCtrl", 
    "_subscribe", 
    "_unsubscribe", 
    "createToolTipContent", 
    "lsCtrl", 
    "lsMissionsCtrl", 
    "onPrbEntitySwitched", 
    "onUnitFlagsChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged", 
    "prbEntity", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/difficulty_view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__onSwitchLevel

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/difficulty_view.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__onUpdateDifficultyLevelsViewState

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/difficulty_view.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__select

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/difficulty_view.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__selectLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/difficulty_view.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__updateLevelStatus

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/difficulty_view.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__updateMissionsStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/difficulty_view.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/difficulty_view.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/difficulty_view.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/difficulty_view.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/difficulty_view.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/difficulty_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/difficulty_view.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView.onUnitPlayerAdded

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/difficulty_view.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/difficulty_view.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView.onUnitPlayerRolesChanged

- Kind: method
- Signature: (self, pInfo, pPermissions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pInfo", 
      "pPermissions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/difficulty_view.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView"
}

### last_stand.gui.impl.lobby.hangar_view.DifficultyView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.DifficultyView"
}

### last_stand.gui.impl.lobby.hangar_view.ExtendedTextTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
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

### last_stand.gui.impl.lobby.hangar_view.ExtendedTextTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ExtendedTextTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/tooltips/extended_text_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.ExtendedTextTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ExtendedTextTooltip"
}

### last_stand.gui.impl.lobby.hangar_view.HANGAR_KEY_BINDINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.hangar_view.HANGAR_SOUND_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### last_stand.gui.impl.lobby.hangar_view.HANGAR_VIEW_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "allVehicles", 
    "getAllVehiclesType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/hangar_settings_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel.allVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel"
}

### last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel.getAllVehiclesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/hangar_settings_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_COMMON_SOUND_SPACE", 
    "_HangarView__app", 
    "_HangarView__escapeHandler", 
    "_HangarView__fillCore", 
    "_HangarView__onAboutClick", 
    "_HangarView__onNarrationClick", 
    "_HangarView__onSettingsUpdated", 
    "_HangarView__onViewLoaded", 
    "_HangarView__setBackground", 
    "_HangarView__windowStatusChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_difficultyController", 
    "_finalize", 
    "_getChildComponents", 
    "_getEvents", 
    "_guiLoader", 
    "_hangarSpace", 
    "_initializeRouter", 
    "_notificationMgr", 
    "_onClose", 
    "_onLoaded", 
    "_onLoading", 
    "_settingsCore", 
    "_subscribe", 
    "_unsubscribe", 
    "createToolTipContent", 
    "getRouterModel", 
    "lsCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__escapeHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__fillCore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__onAboutClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__onNarrationClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__onSettingsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__onViewLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__setBackground

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__windowStatusChanged

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._initializeRouter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

### last_stand.gui.impl.lobby.hangar_view.HangarViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getIsInfoEnabled", 
    "getIsLoadedSetup", 
    "getIsLootBoxEntryPointEnabled", 
    "getSelectedStory", 
    "getShowDailyAnim", 
    "onAboutClick", 
    "onNarrationClick", 
    "onViewLoaded", 
    "setIsInfoEnabled", 
    "setIsLoadedSetup", 
    "setIsLootBoxEntryPointEnabled", 
    "setSelectedStory", 
    "setShowDailyAnim"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.router_model.RouterModel"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.HangarViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/hangar_view_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarViewModel.getIsInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/hangar_view_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarViewModel.getIsLoadedSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/hangar_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarViewModel.getIsLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/hangar_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarViewModel.getSelectedStory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/hangar_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarViewModel.getShowDailyAnim

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/hangar_view_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarViewModel.setIsInfoEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/hangar_view_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarViewModel.setIsLoadedSetup

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/hangar_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarViewModel.setIsLootBoxEntryPointEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/hangar_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarViewModel.setSelectedStory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/hangar_view_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarViewModel.setShowDailyAnim

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/hangar_view_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.HangarWindow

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

### last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.getCurrentQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.getLastSelectedLevel

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.getLevelInfo

- Kind: method
- Signature: (self, levelNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "levelNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.getLevelsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.getSelectedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.selectLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IGuiLoader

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

### last_stand.gui.impl.lobby.hangar_view.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_view.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IGuiLoader", 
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

### last_stand.gui.impl.lobby.hangar_view.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_view.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IGuiLoader", 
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

### last_stand.gui.impl.lobby.hangar_view.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_view.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_view.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_view.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_view.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_view.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_view.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

### last_stand.gui.impl.lobby.hangar_view.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController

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

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.activeQueueLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController"
}

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.append

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController", 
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

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController", 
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

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController", 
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

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController", 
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

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController", 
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

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController", 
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

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController", 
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

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController", 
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

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.postponedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController"
}

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.releasePostponed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController", 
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

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController", 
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

### last_stand.gui.impl.lobby.hangar_view.IRoutableView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.IRoutableView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IRoutableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/routable_view.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getVehicleMenuType", 
    "vehicleMenu"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/key_bindings_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel.getVehicleMenuType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/key_bindings_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel.vehicleMenu

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel"
}

### last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_LSBattleCarouselFilter__lsController", 
    "load", 
    "save"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_filter.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_filter.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSCrewPresenter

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
    "_createTankmanModel"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.LSCrewPresenter._createTankmanModel

- Kind: method
- Signature: (self, tman, battleBoosterBonus, isQuickTrainingEnabled, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSCrewPresenter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "tman", 
      "battleBoosterBonus", 
      "isQuickTrainingEnabled", 
      "vehicleBonusDetails", 
      "vehicleCrewBoosterBonusDetails", 
      "optDeviceBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/crew/ls_crew_presenter.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_LSVehicleInventoryPresenter__battlePass", 
    "_LSVehicleInventoryPresenter__getCurrentArenaBonusType", 
    "_LSVehicleInventoryPresenter__getTelecomRentStatus", 
    "_LSVehicleInventoryPresenter__isTelecomRentalsEnabled", 
    "_LSVehicleInventoryPresenter__lobbyContext", 
    "_LSVehicleInventoryPresenter__onBattlePassSettingsChanged", 
    "_LSVehicleInventoryPresenter__onBuySlot", 
    "_LSVehicleInventoryPresenter__onCacheResync", 
    "_LSVehicleInventoryPresenter__onGoBuyVehicle", 
    "_LSVehicleInventoryPresenter__onGoRecoverVehicle", 
    "_LSVehicleInventoryPresenter__onSelectVehicle", 
    "_LSVehicleInventoryPresenter__onTelecomPendingRentChanged", 
    "_LSVehicleInventoryPresenter__onTokensUpdated", 
    "_LSVehicleInventoryPresenter__onVehicleChanged", 
    "_LSVehicleInventoryPresenter__prbEntity", 
    "_LSVehicleInventoryPresenter__updateModel", 
    "_LSVehicleInventoryPresenter__updateSelectedModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getIsBpEntityValid", 
    "_itemsCache", 
    "_lsCtrl", 
    "_lsVehicleCtrl", 
    "_onLoading", 
    "createToolTipContent", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__getCurrentArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__getTelecomRentStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__isTelecomRentalsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onBattlePassSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onBuySlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onGoBuyVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onGoRecoverVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onSelectVehicle

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onTelecomPendingRentChanged

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onTokensUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__updateSelectedModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._getIsBpEntityValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter.onPrbEntitySwitched

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter", 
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
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LSVehicleParamsPresenter__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDefaultVehicle", 
    "_getVehicle", 
    "_removeConsumables"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.hangar_vehicle_params_presenter.HangarVehicleParamsPresenter"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter._getDefaultVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_vehicle_params_view.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_vehicle_params_view.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter._removeConsumables

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_vehicle_params_view.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_LSVehiclesDailyPresenter__fillVehicles", 
    "_LSVehiclesDailyPresenter__getDailyModel", 
    "_LSVehiclesDailyPresenter__getDailyQuest", 
    "_LSVehiclesDailyPresenter__itemsCache", 
    "_LSVehiclesDailyPresenter__onSyncQuestCompleted", 
    "_LSVehiclesDailyPresenter__onUpdateVehiclesProgress", 
    "_LSVehiclesDailyPresenter__updateCompletedVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "account", 
    "createToolTipContent", 
    "questsCache", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__fillVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_daily_presenter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__getDailyModel

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_daily_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__getDailyQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_daily_presenter.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__onSyncQuestCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_daily_presenter.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__onUpdateVehiclesProgress

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_daily_presenter.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__updateCompletedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_daily_presenter.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_daily_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_daily_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter.account

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter"
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_daily_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter"
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LSVehiclesFilterComponent__createVehiclesDict", 
    "_LSVehiclesFilterComponent__onCacheResync", 
    "_itemsCache", 
    "_lsCtrl", 
    "criteria", 
    "destroy", 
    "initialize", 
    "vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent._LSVehiclesFilterComponent__createVehiclesDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicles_filter_component.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent._LSVehiclesFilterComponent__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicles_filter_component.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent"
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicles_filter_component.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicles_filter_component.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent"
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_LSVehiclesStatisticsPresenter__battlePass", 
    "_LSVehiclesStatisticsPresenter__convertToStatisticsModel", 
    "_LSVehiclesStatisticsPresenter__fillVehicles", 
    "_LSVehiclesStatisticsPresenter__getVehicleStatus", 
    "_LSVehiclesStatisticsPresenter__itemsCache", 
    "_LSVehiclesStatisticsPresenter__onBPVehiclesPointsUpdated", 
    "_LSVehiclesStatisticsPresenter__onPlatoonMembersUpdate", 
    "_LSVehiclesStatisticsPresenter__onUpdateVehicles", 
    "_LSVehiclesStatisticsPresenter__onVehicleClientStateChanged", 
    "_LSVehiclesStatisticsPresenter__platoonCtrl", 
    "_LSVehiclesStatisticsPresenter__rentalsCtrl", 
    "_LSVehiclesStatisticsPresenter__updateVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDailyXPFactor", 
    "_getEvents", 
    "_getMaxBpScore", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__convertToStatisticsModel

- Kind: method
- Signature: (self, vehicle, accountRandomStats, prestigeLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "accountRandomStats", 
      "prestigeLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_statistics_presenter.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__fillVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_statistics_presenter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__getVehicleStatus

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_statistics_presenter.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onBPVehiclesPointsUpdated

- Kind: method
- Signature: (self, updates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updates"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_statistics_presenter.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onPlatoonMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_statistics_presenter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onUpdateVehicles

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_statistics_presenter.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onVehicleClientStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_statistics_presenter.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__updateVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_statistics_presenter.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._getDailyXPFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_statistics_presenter.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_statistics_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._getMaxBpScore

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_statistics_presenter.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_statistics_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_statistics_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter"
}

### last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_STATES_OBSERVER", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController", 
    "_getChildComponents", 
    "createToolTip"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/ls_loadout.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/ls_loadout.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/ls_loadout.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_LootboxEntryPointPresenter__fillEventInfo", 
    "_LootboxEntryPointPresenter__getEnabled", 
    "_LootboxEntryPointPresenter__getEventExpireTime", 
    "_LootboxEntryPointPresenter__itemsCache", 
    "_LootboxEntryPointPresenter__lobbyContext", 
    "_LootboxEntryPointPresenter__lootBoxes", 
    "_LootboxEntryPointPresenter__onAvailabilityChanged", 
    "_LootboxEntryPointPresenter__onBoxesCountChanged", 
    "_LootboxEntryPointPresenter__onLootBoxesStatusChanged", 
    "_LootboxEntryPointPresenter__onServerSettingsChanged", 
    "_LootboxEntryPointPresenter__showMain", 
    "_LootboxEntryPointPresenter__updateBoxesCount", 
    "_LootboxEntryPointPresenter__updateTime", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__fillEventInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEventExpireTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onAvailabilityChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onBoxesCountChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onLootBoxesStatusChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__showMain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter"
}

### last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_MainMenuPresenter__clansMenuItemExists", 
    "_MainMenuPresenter__lobbyContext", 
    "_MainMenuPresenter__onServerSettingsChanged", 
    "_MainMenuPresenter__removeClanIconFromMemory", 
    "_MainMenuPresenter__requestClanEmblem", 
    "_MainMenuPresenter__techTreeEventsListener", 
    "_MainMenuPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_navigateTo", 
    "_onLoading", 
    "onClanEmblem32x32Received", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.shared.view_helpers.emblems.ClanEmblemsHelper", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__requestClanEmblem

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._navigateTo

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter.onClanEmblem32x32Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter.onPrbEntitySwitched

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter", 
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
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter"
}

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_OptionalDevicesAssistantPresenter__onConfigModelUpdated", 
    "_OptionalDevicesAssistantPresenter__onEquipEntered", 
    "_OptionalDevicesAssistantPresenter__onVehicleChanged", 
    "_OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance", 
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createOptionalDevicesAssistantPanel", 
    "_finalize", 
    "_getEvents", 
    "_removeOptionalDevicesAssistantPanel", 
    "_wotPlusController", 
    "createToolTipContent", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onEquipEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance

- Kind: method
- Signature: (self, userHasSubscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userHasSubscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._createOptionalDevicesAssistantPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._removeOptionalDevicesAssistantPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

### last_stand.gui.impl.lobby.hangar_view.ParallaxView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ParallaxView__onSlide", 
    "_ParallaxView__readParallaxConfig", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_subscribe", 
    "_unsubscribe", 
    "lsCtrl", 
    "lsStoryPointCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.ParallaxView._ParallaxView__onSlide

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ParallaxView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/parallax_view.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ParallaxView._ParallaxView__readParallaxConfig

- Kind: method
- Signature: (self, currentSlideID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ParallaxView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentSlideID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/parallax_view.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ParallaxView._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ParallaxView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/parallax_view.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ParallaxView._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ParallaxView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/parallax_view.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.ParallaxView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ParallaxView"
}

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_SettingsPresenter__Any", 
    "_SettingsPresenter__fillModel", 
    "_SettingsPresenter__onAccountSettingsUpdated", 
    "_SettingsPresenter__onUpdateSetting", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__Any

- Kind: method
- Signature: (v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SettingsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "v"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SettingsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated

- Kind: method
- Signature: (self, settingsKey, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SettingsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsKey", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__onUpdateSetting

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SettingsPresenter", 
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

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SettingsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SettingsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SettingsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SettingsPresenter"
}

### last_stand.gui.impl.lobby.hangar_view.SubstateRouter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.SubstateRouter.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SubstateRouter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.SubstateRouter.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SubstateRouter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.SubstateRouter.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SubstateRouter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.SubstateRouter.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SubstateRouter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onClose", 
    "_onEventDisabled", 
    "_onLoading", 
    "lsCtrl", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter._onEventDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehicleFiltersDataProvider__convertSection", 
    "_VehicleFiltersDataProvider__convertToModel", 
    "_VehicleFiltersDataProvider__onCarouselSettingsChange", 
    "_VehicleFiltersDataProvider__onCarouselTypeChanged", 
    "_VehicleFiltersDataProvider__onResetFilter", 
    "_VehicleFiltersDataProvider__onSaveFilter", 
    "_VehicleFiltersDataProvider__settingsCore", 
    "_VehicleFiltersDataProvider__updateCarousel", 
    "_VehicleFiltersDataProvider__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_generateMappings", 
    "_getBaseSpecialSection", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertSection

- Kind: method
- Signature: (self, sectionKey, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sectionKey", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertToModel

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselTypeChanged

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onResetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onSaveFilter

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateCarousel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._generateMappings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._getBaseSpecialSection

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_VehicleMenuPresenter__hangarGuiCtrl", 
    "_VehicleMenuPresenter__hangarSpace", 
    "_VehicleMenuPresenter__initMenuEntries", 
    "_VehicleMenuPresenter__onNavigate", 
    "_VehicleMenuPresenter__onVehicleChanged", 
    "_VehicleMenuPresenter__onVehicleChanging", 
    "_VehicleMenuPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "cameraController", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter.cameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_VehiclePlaylistsPresenter__closeDialog", 
    "_VehiclePlaylistsPresenter__goBack", 
    "_VehiclePlaylistsPresenter__onCreatePlaylist", 
    "_VehiclePlaylistsPresenter__onDeletePlaylist", 
    "_VehiclePlaylistsPresenter__onDirtyClean", 
    "_VehiclePlaylistsPresenter__onDirtyEditFlagChanged", 
    "_VehiclePlaylistsPresenter__onDiscardAndExit", 
    "_VehiclePlaylistsPresenter__onEnabledStatusChanged", 
    "_VehiclePlaylistsPresenter__onGoToAboutVehicle", 
    "_VehiclePlaylistsPresenter__onModifiedPlaylistDiscarded", 
    "_VehiclePlaylistsPresenter__onModifyPlaylist", 
    "_VehiclePlaylistsPresenter__onOpenDeleteConfirm", 
    "_VehiclePlaylistsPresenter__onOpenImportConfirm", 
    "_VehiclePlaylistsPresenter__onPlaylistSaved", 
    "_VehiclePlaylistsPresenter__onSavePlaylist", 
    "_VehiclePlaylistsPresenter__onSelectPlaylist", 
    "_VehiclePlaylistsPresenter__performPlaylistCreation", 
    "_VehiclePlaylistsPresenter__performPlaylistDeletion", 
    "_VehiclePlaylistsPresenter__refillModel", 
    "_VehiclePlaylistsPresenter__showDeleteConfirmDialog", 
    "_VehiclePlaylistsPresenter__showImportConfirmDialog", 
    "_VehiclePlaylistsPresenter__showParamDialog", 
    "_VehiclePlaylistsPresenter__vehiclePlaylistsCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getSelectedID", 
    "_onLoading", 
    "_setSelectedID"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__closeDialog

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onCreatePlaylist

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDeletePlaylist

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyClean

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyEditFlagChanged

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDiscardAndExit

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onEnabledStatusChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onGoToAboutVehicle

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifiedPlaylistDiscarded

- Kind: method
- Signature: (self, playlistStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playlistStrID", 
      "playlistData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifyPlaylist

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenDeleteConfirm

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenImportConfirm

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onPlaylistSaved

- Kind: method
- Signature: (self, playlistID, playlist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playlistID", 
      "playlist"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSavePlaylist

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSelectPlaylist

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistCreation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playlistID", 
      "playlistData", 
      "skipRedirect"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistDeletion

- Kind: method
- Signature: (self, playlistID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playlistID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__refillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showDeleteConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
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

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showImportConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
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

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showParamDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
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

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._setSelectedID

- Kind: method
- Signature: (self, plID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_VehiclesInfoPresenter__customizationService", 
    "_VehiclesInfoPresenter__fillVehicles", 
    "_VehiclesInfoPresenter__onUpdateVehicles", 
    "_VehiclesInfoPresenter__rentalsCtrl", 
    "_VehiclesInfoPresenter__setItem", 
    "_VehiclesInfoPresenter__setupVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem

- Kind: method
- Signature: (self, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._toModelItem

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent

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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent", 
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

### last_stand.gui.impl.lobby.hangar_view.WindowFlags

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

### last_stand.gui.impl.lobby.hangar_view.WindowImpl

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

### last_stand.gui.impl.lobby.hangar_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl", 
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

### last_stand.gui.impl.lobby.hangar_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl", 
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

### last_stand.gui.impl.lobby.hangar_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl", 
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

### last_stand.gui.impl.lobby.hangar_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl", 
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

### last_stand.gui.impl.lobby.hangar_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl"
}

### last_stand.gui.impl.lobby.hangar_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl", 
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

### last_stand.gui.impl.lobby.hangar_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl", 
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

### last_stand.gui.impl.lobby.hangar_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl", 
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

### last_stand.gui.impl.lobby.hangar_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl"
}

### last_stand.gui.impl.lobby.hangar_view.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.hangar_view._logger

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

### last_stand.gui.impl.lobby.hangar_view.app_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "appLoader"
  ], 
  "bases": [
    "__builtin__.property"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### last_stand.gui.impl.lobby.hangar_view.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### last_stand.gui.impl.lobby.hangar_view.getLobbyStateMachine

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
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.getSharedMenuItems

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
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/utils.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.showInfoPage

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

### last_stand.gui.impl.lobby.hangar_view.showLobbyMenu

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
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_view.showNarrationWindowView

- Kind: function
- Signature: (useQueue=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "useQueue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/event_dispatcher.py", 
    "first_line": 137, 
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

- last_stand.gui.impl.lobby.hangar_view.AccountStyles — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.AccountStyles._AccountStyles__onCacheResync (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.AccountStyles — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.AccountStyles._AccountStyles__updateCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.AccountStyles — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.AccountStyles.destroy (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.AccountStyles — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.AccountStyles.initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.AccountStyles — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.AccountStyles.recalculate (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.AccountStyles — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.AccountStyles.criteria (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.AccountStyles — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.AccountStyles.vehiclesWith3DStyles (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.AccountStyles — INHERITS → gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__checkLootBox (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__fillCommonInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__fillPlayerInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__fillRewardsInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__fillViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__filterBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__geProgressPointsCountFromTokens (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getCreditsBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getDailyProgressPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getLeaderboardPosition (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getPersonalVO (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getProgressPointsBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getQuestBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__playVoiceover (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.BattleResultView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.BattleResultView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView — INHERITS → last_stand.gui.impl.lobby.base_view.BaseView (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__fillViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__onSwitchLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__onUpdateDifficultyLevelsViewState (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__select (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__selectLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__updateLevelStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__updateMissionsStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.DifficultyView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.DifficultyView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.DifficultyView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.DifficultyView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.DifficultyView.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.DifficultyView.onUnitFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.DifficultyView.onUnitPlayerAdded (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.DifficultyView.onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.DifficultyView.onUnitPlayerRolesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.DifficultyView.prbEntity (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.DifficultyView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.ExtendedTextTooltip — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ExtendedTextTooltip — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ExtendedTextTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel.getAllVehiclesType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel.allVehicles (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarViewModel.getIsInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarViewModel.getIsLoadedSetup (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarViewModel.getIsLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarViewModel.getSelectedStory (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarViewModel.getShowDailyAnim (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarViewModel.setIsInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarViewModel.setIsLoadedSetup (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarViewModel.setIsLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarViewModel.setSelectedStory (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarViewModel.setShowDailyAnim (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.router_model.RouterModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__escapeHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__fillCore (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__onAboutClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__onNarrationClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__onSettingsUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__onViewLoaded (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__setBackground (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__windowStatusChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView._initializeRouter (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView._onClose (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView._onLoaded (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.HangarView.getRouterModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__app (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.HangarView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.HangarView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.HangarView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.HangarView — INHERITS → gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.HangarWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IGuiLoader.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IGuiLoader.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IGuiLoader.formatters (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IGuiLoader.layoutManager (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IGuiLoader.resourceManager (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IGuiLoader.scale (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IGuiLoader.systemLocale (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IGuiLoader.tutorial (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IGuiLoader.uiLogger (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IGuiLoader.windowsManager (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.destroy (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.getAnchorParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.refreshSpace (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.removeVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.spaceLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updateVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.inited (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.isModelLoaded (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.isPremium (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.space (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.spaceID (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.spaceInited (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.spacePath (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.videoCameraController (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.IHangarSpace.visibilityMask (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.append (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.hasLock (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.hasWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.isExecuting (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.lock (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.postponeActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.releasePostponed (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.unlock (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.postponedCount (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.IRoutableView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.IRoutableView.getRouterModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IRoutableView — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.applySetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.applySettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.applyStorages (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.clearStorages (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.getSetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.packSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.previewSetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.revertSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.isReady (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.options (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.serverSettings (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.ISettingsCore.storages (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel.getVehicleMenuType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel.vehicleMenu (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter.load (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter.save (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter — INHERITS → gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LSCrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSCrewPresenter._createTankmanModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSCrewPresenter — INHERITS → gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__getCurrentArenaBonusType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__getTelecomRentStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__isTelecomRentalsEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onBattlePassSettingsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onBuySlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onCacheResync (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onGoBuyVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onGoRecoverVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onSelectVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onTelecomPendingRentChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onTokensUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__updateSelectedModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._getIsBpEntityValid (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__prbEntity (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter._getDefaultVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter._getVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter._removeConsumables (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.hangar_vehicle_params_presenter.HangarVehicleParamsPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__fillVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__getDailyModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__getDailyQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__onSyncQuestCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__onUpdateVehiclesProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__updateCompletedVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter.account (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent._LSVehiclesFilterComponent__createVehiclesDict (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent._LSVehiclesFilterComponent__onCacheResync (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent.destroy (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent.initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent.criteria (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent.vehicles (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent — INHERITS → gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__convertToStatisticsModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__fillVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__getVehicleStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onBPVehiclesPointsUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onPlatoonMembersUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onUpdateVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onVehicleClientStateChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__updateVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._getDailyXPFactor (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._getMaxBpScore (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter._createAmmunitionGroupsController (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__fillEventInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEventExpireTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onAvailabilityChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onBoxesCountChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onLootBoxesStatusChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onServerSettingsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__showMain (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateBoxesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__requestClanEmblem (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._navigateTo (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter.onClanEmblem32x32Received (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter — INHERITS → gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onConfigModelUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onEquipEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._createOptionalDevicesAssistantPanel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._removeOptionalDevicesAssistantPanel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.ParallaxView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ParallaxView._ParallaxView__onSlide (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ParallaxView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ParallaxView._ParallaxView__readParallaxConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ParallaxView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ParallaxView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ParallaxView — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ParallaxView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ParallaxView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.ParallaxView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ParallaxView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__Any (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__fillModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__onUpdateSetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.SettingsPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.SubstateRouter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.SubstateRouter.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SubstateRouter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.SubstateRouter.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SubstateRouter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.SubstateRouter.isObservingState (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SubstateRouter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.SubstateRouter.onEnterState (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SubstateRouter — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter._onClose (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter._onEventDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertToModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselSettingsChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselTypeChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onResetFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onSaveFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateCarousel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._generateMappings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._getBaseSpecialSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter.cameraController (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__closeDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__goBack (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onCreatePlaylist (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDeletePlaylist (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyClean (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyEditFlagChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDiscardAndExit (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onEnabledStatusChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onGoToAboutVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifiedPlaylistDiscarded (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifyPlaylist (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenDeleteConfirm (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenImportConfirm (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onPlaylistSaved (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSavePlaylist (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSelectPlaylist (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistCreation (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistDeletion (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__refillModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showDeleteConfirmDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showImportConfirmDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showParamDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._getSelectedID (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._setSelectedID (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent._constructChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent._getChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent._getRoot (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent._initChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent._prepareChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent._prepareChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent._registerChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent._removeChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent._setChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent._unregisterChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.ViewComponent.setEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.ViewComponent.dependencies (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.ViewComponent.dependents (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.WindowImpl._onClosed (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.WindowImpl._onMinimize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.WindowImpl.cascade (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.WindowImpl.center (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_view.WindowImpl.move (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.WindowImpl.area (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_view.WindowImpl.windowModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.app_getter — INHERITS → __builtin__.property (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.impl.lobby.hangar_view — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- last_stand.gui.impl.lobby.hangar_view — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- last_stand.gui.impl.lobby.hangar_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- last_stand.gui.impl.lobby.hangar_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- last_stand.gui.impl.lobby.hangar_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.hangar_view — IMPORTS → logging (Runtime module namespace reference)
- last_stand.gui.impl.lobby.hangar_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:00:32Z | runtime_introspection | Read-only REPL inventory: 456 symbols and 461 relationships.
