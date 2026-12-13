# comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view runtime API

- Module: comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:41Z
- Symbols: 190
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "BattleAchievementsSubPresenter", 
    "BattleResultsEnv", 
    "Comp7LightBattleResultsSubPresenter", 
    "Comp7LightBattleResultsView", 
    "Comp7LightBattleResultsViewModel", 
    "Comp7LightBattleResultsWindow", 
    "Comp7LightFlagWindow", 
    "DailyTabs", 
    "FairplayViolations", 
    "IBattleResultsService", 
    "IBlurController", 
    "IConnectionManager", 
    "IHangarSpace", 
    "IRoutableView", 
    "ImmediateSceneBlurConfig", 
    "R", 
    "RANDOM_BATTLE_RESULTS_SOUND_SPACE", 
    "SubstateRouter", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "absolute_import", 
    "checkIfDeserter", 
    "dependency", 
    "getComp7LightProgressionCategoriesPresenters", 
    "getLobbyStateMachine", 
    "partial", 
    "showDailyQuests", 
    "typing"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleAchievementsSubPresenter__setAchievementsResults", 
    "createToolTipContent", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults

- Kind: method
- Signature: (self, achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_clearMusicEvent", 
    "_getLastWinStatus", 
    "_onMusicFinished", 
    "_sounds", 
    "sessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv._clearMusicEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv._getLastWinStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv._onMusicFinished

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getViewModelType"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsSubPresenter"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_Comp7LightBattleResultsView__battleResults", 
    "_Comp7LightBattleResultsView__blurCtrl", 
    "_Comp7LightBattleResultsView__connectionMgr", 
    "_Comp7LightBattleResultsView__createFlagWindow", 
    "_Comp7LightBattleResultsView__hangarSpace", 
    "_Comp7LightBattleResultsView__localStorage", 
    "_POST_BATTLE_BLUR_SETTINGS_KEY", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_getEvents", 
    "_onClose", 
    "_onLoading", 
    "_onOpenMissions", 
    "arenaUniqueID", 
    "blur", 
    "createContextMenu", 
    "createToolTipContent", 
    "getLocalStorage", 
    "getRouterModel", 
    "saveLocalStorage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._Comp7LightBattleResultsView__createFlagWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._onOpenMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.blur

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.getLocalStorage

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.saveLocalStorage

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "FINANCIAL_REPORT", 
    "OVERVIEW", 
    "PROGRESSION", 
    "TEAMS_STATISTICS", 
    "_initialize", 
    "additionalBonus", 
    "baseCaptureInfo", 
    "battleInfo", 
    "financialReport", 
    "getAchievements", 
    "getAchievementsType", 
    "getAdditionalBonusType", 
    "getBaseCaptureInfoType", 
    "getBattleInfoType", 
    "getDetailedPersonalEfficiency", 
    "getDetailedPersonalEfficiencyType", 
    "getFinancialReportType", 
    "getPathToPlugins", 
    "getPathToPluginsType", 
    "getRouterType", 
    "getScheduleInfoType", 
    "getTeamStatsType", 
    "getWarningType", 
    "onClose", 
    "onOpenMissions", 
    "router", 
    "scheduleInfo", 
    "setAchievements", 
    "setDetailedPersonalEfficiency", 
    "setPathToPlugins", 
    "setWarningType", 
    "teamStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.additionalBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.baseCaptureInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.battleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.financialReport

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getAchievementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getAdditionalBonusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getBaseCaptureInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getBattleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiencyType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getFinancialReportType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getPathToPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getPathToPluginsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getRouterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getScheduleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getTeamStatsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getWarningType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.router

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.scheduleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.setAchievements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.setDetailedPersonalEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.setPathToPlugins

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.setWarningType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.teamStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightFlagWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.DailyTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "PREMIUM_MISSIONS", 
    "QUESTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AFK", 
    "AFK_NO_WARNING_MSG", 
    "BR_DESERTER", 
    "COMP7_DESERTER", 
    "COMP7_DESERTER_NO_WARNING_MSG", 
    "COMP7_LIGHT_DESERTER", 
    "DESERTER", 
    "EPIC_DESERTER", 
    "EVENT_AFK", 
    "EVENT_DESERTER", 
    "FUN_RANDOM_AFK", 
    "FUN_RANDOM_AFK_NO_WARNING_MSG", 
    "FUN_RANDOM_DESERTER", 
    "GRINCH_AFK", 
    "GRINCH_DESERTER", 
    "LS_AFK", 
    "LS_AFK_WARNING_MSG", 
    "LS_DESERTER", 
    "SUICIDE", 
    "_FairplayViolations__type2violations", 
    "_FairplayViolations__violation2type", 
    "getViolationType", 
    "getViolationsByType", 
    "setViolationType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations.getViolationType

- Kind: method
- Signature: (cls, violationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations.getViolationsByType

- Kind: method
- Signature: (cls, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations.setViolationType

- Kind: method
- Signature: (cls, violationName, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "createBlur", 
    "getSettingsByAlias"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController.createBlur

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController.getSettingsByAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IRoutableView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IRoutableView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IRoutableView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ImmediateSceneBlurConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.RANDOM_BATTLE_RESULTS_SOUND_SPACE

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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.checkIfDeserter

- Kind: function
- Signature: (reusable, fairplayViolation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.getComp7LightProgressionCategoriesPresenters

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.showDailyQuests

- Kind: function
- Signature: (subTab=, questId=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv._clearMusicEvent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv._onMusicFinished (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv.start (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv.stop (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getAchievements (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getAdditionalBonusType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getBaseCaptureInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getPathToPlugins (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getPathToPluginsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getRouterType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getScheduleInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getWarningType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.setAchievements (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.setPathToPlugins (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.setWarningType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.additionalBonus (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.baseCaptureInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.battleInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.financialReport (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.router (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.scheduleInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.teamStats (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._Comp7LightBattleResultsView__createFlagWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._onClose (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._onOpenMissions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.getLocalStorage (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.getRouterModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.saveLocalStorage (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.arenaUniqueID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.blur (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView — INHERITS → gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightFlagWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.DailyTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations.getViolationType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations.getViolationsByType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations.setViolationType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.postResult (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.requestResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController.createBlur (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController.getSettingsByAlias (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.disconnect (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.initiateConnection (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.isConnected (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.isDisconnected (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.isStandalone (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.setLastLogin (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.areaID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.availableHosts (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.connectionMethod (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.databaseID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.lastLoginName (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.loginName (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.peripheryID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.serverUserName (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.url (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.destroy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.getAnchorParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.refreshSpace (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.removeVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.spaceLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updateVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.inited (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.isModelLoaded (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.isPremium (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.space (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.spaceID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.spaceInited (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.spacePath (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.videoCameraController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.visibilityMask (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IRoutableView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IRoutableView.getRouterModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IRoutableView — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ImmediateSceneBlurConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter.isObservingState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter.onEnterState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._constructChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._getChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._getRoot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._initChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._prepareChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._registerChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._removeChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._setChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.prepare (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.setEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.dependencies (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.dependents (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl._onClosed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl._onMinimize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.cascade (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.center (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.move (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.area (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.windowModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:41Z | runtime_introspection | Read-only REPL inventory: 190 symbols and 188 relationships.
