# gui.impl.lobby.clan_supply.pages.quests_page runtime API

- Module: gui.impl.lobby.clan_supply.pages.quests_page
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:22Z
- Symbols: 116
- Resources: 0

## Runtime symbols

### gui.impl.lobby.clan_supply.pages.quests_page

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "BUBBLES_ALIAS", 
    "ClaimRewardsCtx", 
    "ConditionRuleType", 
    "ConditionSquadState", 
    "DataNames", 
    "DataQuestStatus", 
    "IClanNotificationController", 
    "IWebController", 
    "QuestCondition", 
    "QuestModel", 
    "QuestSquadState", 
    "QuestStatus", 
    "QuestsPage", 
    "R", 
    "SOUNDS", 
    "ScreenStatus", 
    "SimpleNotifier", 
    "SoundGroups", 
    "SubModelPresenter", 
    "SystemMessages", 
    "_ExistAlternativeConditionLocalizationKeys", 
    "_ExistAlternativeSquadStateLocalizationKeys", 
    "_ExistMainConditionLocalizationKeys", 
    "_ExistMainSquadStateLocalizationKeys", 
    "_QuestDataConditionToModelCondition", 
    "_QuestDataSquadStateToModelSquadState", 
    "_QuestDataStatusToModelStatus", 
    "_logger", 
    "adisp_process", 
    "backport", 
    "composeBonuses", 
    "createBackportTooltipDecorator", 
    "dependency", 
    "first", 
    "g_clanCache", 
    "getCurrencyReward", 
    "json", 
    "logging", 
    "nextTick", 
    "packBonusModelAndTooltipData", 
    "showStrongholds", 
    "time_utils", 
    "typing"
  ]
}

### gui.impl.lobby.clan_supply.pages.quests_page.BUBBLES_ALIAS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx"
}

### gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx"
}

### gui.impl.lobby.clan_supply.pages.quests_page.ConditionRuleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EXP", 
    "FRAGS", 
    "FULL_DAMAGE", 
    "WIN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.clan_supply.pages.quests_page.ConditionSquadState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DETACHMENT", 
    "PLATOON", 
    "SOLO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.clan_supply.pages.quests_page.DataNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "PROGRESSION_PROGRESS", 
    "PROGRESSION_SETTINGS", 
    "QUESTS_INFO", 
    "QUESTS_INFO_POST"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.clan_supply.pages.quests_page.DataQuestStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMPLETE", 
    "INCOMPLETE", 
    "REWARD_AVAILABLE", 
    "REWARD_PENDING"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getCounters", 
    "resetCounters", 
    "setCounters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController.getCounters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController.resetCounters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController.setCounters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "EXP", 
    "FRAGS", 
    "FULL_DAMAGE", 
    "WIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_initialize", 
    "getAlternativeCondition", 
    "getAlternativeSquadState", 
    "getConditionParams", 
    "getCurrentProgress", 
    "getLevel", 
    "getMainCondition", 
    "getMainSquadState", 
    "getRequiredProgress", 
    "getRewards", 
    "getRewardsType", 
    "getStatus", 
    "setAlternativeCondition", 
    "setAlternativeSquadState", 
    "setConditionParams", 
    "setCurrentProgress", 
    "setLevel", 
    "setMainCondition", 
    "setMainSquadState", 
    "setRequiredProgress", 
    "setRewards", 
    "setStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getAlternativeCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getAlternativeSquadState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getConditionParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getMainCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getMainSquadState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getRequiredProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setAlternativeCondition

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setAlternativeSquadState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setConditionParams

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setMainCondition

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setMainSquadState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setRequiredProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestSquadState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DETACHMENT", 
    "PLATOON", 
    "SOLO", 
    "SOLO_AND_PLATOON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "COMPLETE", 
    "DISABLED", 
    "IN_PROGRESS", 
    "REWARD_AVAILABLE", 
    "REWARD_PENDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_QuestsPage__cachedQuestData", 
    "_QuestsPage__fillQuestModel", 
    "_QuestsPage__getConditionParams", 
    "_QuestsPage__getQuestSquadState", 
    "_QuestsPage__isPreviousRewardsEmpty", 
    "_QuestsPage__notificationCtrl", 
    "_QuestsPage__notifier", 
    "_QuestsPage__onClaimReward", 
    "_QuestsPage__onDataFailed", 
    "_QuestsPage__onDataReceived", 
    "_QuestsPage__onGoToClans", 
    "_QuestsPage__onRefresh", 
    "_QuestsPage__restartNotifier", 
    "_QuestsPage__tooltips", 
    "_QuestsPage__updateClanInfo", 
    "_QuestsPage__updateQuests", 
    "_QuestsPage__updateState", 
    "_QuestsPage__webController", 
    "_getCallbacks", 
    "_getEvents", 
    "createToolTip", 
    "finalize", 
    "getTooltipData", 
    "initialize", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__fillQuestModel

- Kind: method
- Signature: (self, questData, prevQuestData, screenStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__getConditionParams

- Kind: method
- Signature: (rules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__getQuestSquadState

- Kind: method
- Signature: (conditionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__isPreviousRewardsEmpty

- Kind: method
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onClaimReward

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onDataFailed

- Kind: method
- Signature: (self, dataName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onDataReceived

- Kind: method
- Signature: (self, dataName, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onGoToClans

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__restartNotifier

- Kind: method
- Signature: (self, timeUntilUpdateState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__updateClanInfo

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__updateQuests

- Kind: method
- Signature: (self, questsInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

### gui.impl.lobby.clan_supply.pages.quests_page.SOUNDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ENTER_EVENT", 
    "EXIT_EVENT", 
    "STATE_HANGAR_FILTERED", 
    "STATE_HANGAR_FILTERED_OFF", 
    "STATE_HANGAR_FILTERED_ON", 
    "STATE_HANGAR_PLACE", 
    "STATE_HANGAR_PLACE_CLANS", 
    "STATE_HP_CLANS_INSIDE", 
    "STATE_HP_CLANS_INSIDE_MAIN", 
    "STATE_HP_CLANS_INSIDE_SUPPLY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.clan_supply.pages.quests_page.ScreenStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ERROR", 
    "IN_PROGRESS", 
    "PENDING", 
    "PLAYER_NOT_IN_CLAN", 
    "PREVIOUS_REWARDS", 
    "REWARD_AVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.clan_supply.pages.quests_page.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.impl.lobby.clan_supply.pages.quests_page.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SimpleNotifier"
}

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.quests_page._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.clan_supply.pages.quests_page.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.pages.quests_page.composeBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.pages.quests_page.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.pages.quests_page.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.pages.quests_page.g_clanCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

### gui.impl.lobby.clan_supply.pages.quests_page.getCurrencyReward

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.pages.quests_page.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.pages.quests_page.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.pages.quests_page.showStrongholds

- Kind: function
- Signature: (url=, reloadView=False)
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

- gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx.getRequestType (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.ConditionRuleType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.ConditionSquadState — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.DataNames — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.DataQuestStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController.getCounters (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController.resetCounters (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController.setCounters (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.addListener (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.changeState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.fini (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getAccountProfile (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getClanCommonData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getClanDbID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getClanDossier (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getLimits (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getStateID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getWebRequester (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.init (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.invalidate (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.isLoggedOn (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.login (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.onStateUpdated (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.removeListener (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.requestUsers (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.resyncLogin (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.sendRequest (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.start (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.stop (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.pages.quests_page.IWebController.isStarted (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestCondition — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel._initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getAlternativeCondition (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getAlternativeSquadState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getConditionParams (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getMainCondition (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getMainSquadState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getRequiredProgress (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getStatus (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setAlternativeCondition (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setAlternativeSquadState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setConditionParams (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setMainCondition (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setMainSquadState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setRequiredProgress (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setStatus (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestSquadState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__fillQuestModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__getConditionParams (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__getQuestSquadState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__isPreviousRewardsEmpty (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onClaimReward (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onDataFailed (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onDataReceived (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onGoToClans (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onRefresh (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__restartNotifier (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__updateClanInfo (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__updateQuests (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__updateState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._getEvents (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.finalize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.viewModel (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.SOUNDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.ScreenStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.SimpleNotifier — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.clan_supply.pages.quests_page — EXPOSES_RUNTIME_INSTANCE → gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.impl.lobby.clan_supply.pages.quests_page — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.quests_page — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.quests_page — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.quests_page — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.quests_page — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.quests_page — IMPORTS → json (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.quests_page — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.quests_page — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:55Z | runtime_introspection | Read-only REPL inventory: 116 symbols and 114 relationships.
- 2026-12-13T12:23:22Z | runtime_introspection | Read-only REPL inventory: 116 symbols and 114 relationships.
