# gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress runtime API

- Module: gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:54:14Z
- Symbols: 155
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "AwardsManager", 
    "ChallengeMissionUIDataPacker", 
    "ChallengesMissionsProgressModel", 
    "ChallengesMissionsProgressPresenter", 
    "ExtendedTextTooltip", 
    "IChallengesController", 
    "IEventsCache", 
    "IProgressionCategoryPresenter", 
    "R", 
    "ViewComponent", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "first", 
    "getBattleResults", 
    "getChallengesPostBattleBonusPacker", 
    "isChallengeFailQuest", 
    "packBonusModelAndTooltipData", 
    "parseChallengeQuestId", 
    "showChallenges"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip._fillBonusesArray

- Kind: method
- Signature: (bonusModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip._getHeader

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip._getHeaderCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip._getHeaderWithCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_AwardsManager__bonusesLayout", 
    "composeBonuses", 
    "composeVisibleBonuses", 
    "finalize", 
    "hideInvisible", 
    "init", 
    "sortBonuses", 
    "sortMergeBonuses", 
    "sortVisibleBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager.composeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager.composeVisibleBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager.finalize

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager.hideInvisible

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager.init

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager.sortBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager.sortMergeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager.sortVisibleBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBonusPacker", 
    "_packBonuses", 
    "_packPostBattleConds", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker._getBonusPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker._packBonuses

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker._packPostBattleConds

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "challengeQuest", 
    "getChallengeQuestType", 
    "onNavigate"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressModel.challengeQuest

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressModel.getChallengeQuestType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_ChallengesMissionsProgressPresenter__challenges", 
    "_ChallengesMissionsProgressPresenter__createModel", 
    "_ChallengesMissionsProgressPresenter__eventsCache", 
    "_ChallengesMissionsProgressPresenter__onNavigate", 
    "_ChallengesMissionsProgressPresenter__setNavigationStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateModel", 
    "_updateProgress", 
    "createToolTip", 
    "createToolTipContent", 
    "getPathToResource", 
    "getTooltipData", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter._ChallengesMissionsProgressPresenter__createModel

- Kind: method
- Signature: (self, challengeQuestModel, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter._ChallengesMissionsProgressPresenter__onNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter._ChallengesMissionsProgressPresenter__setNavigationStatus

- Kind: method
- Signature: (self, model, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter._updateProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ExtendedTextTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ExtendedTextTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ExtendedTextTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ExtendedTextTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ExtendedTextTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.activateChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.activeChallengeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.availableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.challengesAvailableForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.getChallenge

- Kind: method
- Signature: (self, challengeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.getChallengeProgress

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.getNearestChallengeFinishTime

- Kind: method
- Signature: (self, challenges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.getSoonEndingChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.getSoonEndingChallengesForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.getSortedChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.getTimeToNearestChallengeEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.getTimeToUpdateAvailableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.isChallengeCompleted

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.isEnoughMoneyForRestart

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.iterChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.restartChallenge

- Kind: method
- Signature: (self, challengeID, isFree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.surrenderChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.systemConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IProgressionCategoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getPathToResource", 
    "getViewAlias"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IProgressionCategoryPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IProgressionCategoryPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IProgressionCategoryPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IProgressionCategoryPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent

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

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.createTooltipContentDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.getBattleResults

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.getChallengesPostBattleBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.isChallengeFailQuest

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.parseChallengeQuestId

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.showChallenges

- Kind: function
- Signature: (challengeID=)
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

- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AdditionalRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager.composeBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager.composeVisibleBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager.finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager.hideInvisible (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager.sortBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager.sortMergeBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager.sortVisibleBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.AwardsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker._packBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker._packPostBattleConds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker.pack (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengeMissionUIDataPacker — INHERITS → gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressModel.getChallengeQuestType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressModel.challengeQuest (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter._ChallengesMissionsProgressPresenter__createModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter._ChallengesMissionsProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter._ChallengesMissionsProgressPresenter__setNavigationStatus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ChallengesMissionsProgressPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ExtendedTextTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ExtendedTextTooltip — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ExtendedTextTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.getChallenge (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController.systemConfig (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IChallengesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IProgressionCategoryPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IProgressionCategoryPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.IProgressionCategoryPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.challenges_missions_progress — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:14Z | runtime_introspection | Read-only REPL inventory: 155 symbols and 147 relationships.
