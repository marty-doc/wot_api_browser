# gui.impl.lobby.battle_pass.states runtime API

- Module: gui.impl.lobby.battle_pass.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:54:01Z
- Symbols: 216
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_pass.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 61, 
  "attribute_names": [
    "BattlePassState", 
    "BuyLevelsBattlePassState", 
    "BuyPassBattlePassState", 
    "BuyPassRewardsBattlePassState", 
    "ChapterChoiceBattlePassState", 
    "HijackTransition", 
    "HolidayFinalBattlePassState", 
    "IBattlePassController", 
    "IGuiLoader", 
    "LobbyState", 
    "LobbyStateDescription", 
    "PostProgressionBattlePassState", 
    "ProgressionBattlePassState", 
    "R", 
    "STATES", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "TYPE_CHECKING", 
    "TankmenBattlePassState", 
    "TransitionType", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "ViewLobbyState", 
    "_BP", 
    "_BattlePassPresenterState", 
    "_INITIAL_STATE_ID", 
    "_isHoliday", 
    "_isHolidayComplete", 
    "_shouldNavigateToProgression", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getExtraVideoURL", 
    "getInfoPageURL", 
    "getIntroVideoURL", 
    "getLobbyStateMachine", 
    "int2roman", 
    "isExtraChapterSeen", 
    "isExtraIntroVideoEnabled", 
    "isExtraVideoShown", 
    "isIntroEnabled", 
    "isIntroShown", 
    "isIntroVideoEnabled", 
    "isIntroVideoShown", 
    "isRomanNumberForbidden", 
    "nextTick", 
    "registerStates", 
    "registerTransitions", 
    "setExtraChapterSeen", 
    "setExtraVideoShown", 
    "setIntroVideoShown", 
    "showBrowserOverlayView", 
    "showIntroView", 
    "showOverlayVideo", 
    "viewvalues"
  ]
}

### gui.impl.lobby.battle_pass.states.BattlePassState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### gui.impl.lobby.battle_pass.states.BattlePassState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.BattlePassState"
}

### gui.impl.lobby.battle_pass.states.BattlePassState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.BattlePassState"
}

### gui.impl.lobby.battle_pass.states.BattlePassState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.BattlePassState"
}

### gui.impl.lobby.battle_pass.states.BuyLevelsBattlePassState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
  ]
}

### gui.impl.lobby.battle_pass.states.BuyPassBattlePassState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
  ]
}

### gui.impl.lobby.battle_pass.states.BuyPassBattlePassState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.BuyPassBattlePassState"
}

### gui.impl.lobby.battle_pass.states.BuyPassRewardsBattlePassState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
  ]
}

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_ChapterChoiceBattlePassState__battlePass", 
    "_ChapterChoiceBattlePassState__gui", 
    "_ChapterChoiceBattlePassState__onExtraVideoShown", 
    "_ChapterChoiceBattlePassState__onIntroShown", 
    "_ChapterChoiceBattlePassState__onVideoShown", 
    "_ChapterChoiceBattlePassState__showIntros", 
    "_ChapterChoiceBattlePassState__updateSelectedChapter", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getNavigationDescriptionArgs", 
    "_getNavigationInfos", 
    "_onEntered", 
    "_onExited", 
    "compareParams", 
    "goTo", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
  ]
}

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__onExtraVideoShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__onIntroShown

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__onVideoShown

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__showIntros

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__updateSelectedChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._getNavigationDescriptionArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._getNavigationInfos

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

### gui.impl.lobby.battle_pass.states.HijackTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.GuardTransition"
  ]
}

### gui.impl.lobby.battle_pass.states.HijackTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.HijackTransition"
}

### gui.impl.lobby.battle_pass.states.HijackTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.HijackTransition"
}

### gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "goTo", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
  ]
}

### gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState"
}

### gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

### gui.impl.lobby.battle_pass.states.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### gui.impl.lobby.battle_pass.states.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

### gui.impl.lobby.battle_pass.states.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

### gui.impl.lobby.battle_pass.states.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

### gui.impl.lobby.battle_pass.states.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

### gui.impl.lobby.battle_pass.states.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

### gui.impl.lobby.battle_pass.states.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

### gui.impl.lobby.battle_pass.states.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

### gui.impl.lobby.battle_pass.states.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

### gui.impl.lobby.battle_pass.states.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

### gui.impl.lobby.battle_pass.states.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

### gui.impl.lobby.battle_pass.states.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

### gui.impl.lobby.battle_pass.states.LobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_LobbyState__onWindowStatusChanged", 
    "_LobbyState__shouldDisposeView", 
    "_LobbyState__subscribeToWindowChanges", 
    "_LobbyState__unsubscribeFromWindowChanges", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onViewExternallyDestroyed", 
    "addGuardTransition", 
    "addNavigationTransition", 
    "compareParams", 
    "getBackNavigationDescription", 
    "getMachine", 
    "getNavigationDescription", 
    "getViewKey", 
    "goBack", 
    "goTo", 
    "makeTransition", 
    "parentOf", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.impl.lobby.battle_pass.states.LobbyState._LobbyState__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueWindowId, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState._LobbyState__shouldDisposeView

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState._LobbyState__subscribeToWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState.addGuardTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState.goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState.makeTransition

- Kind: method
- Signature: (self, transitionType, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState.parentOf

- Kind: method
- Signature: (cls, childStateCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

### gui.impl.lobby.battle_pass.states.LobbyStateDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_pass.states.PostProgressionBattlePassState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
  ]
}

### gui.impl.lobby.battle_pass.states.PostProgressionBattlePassState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.PostProgressionBattlePassState"
}

### gui.impl.lobby.battle_pass.states.ProgressionBattlePassState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
  ]
}

### gui.impl.lobby.battle_pass.states.ProgressionBattlePassState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.ProgressionBattlePassState"
}

### gui.impl.lobby.battle_pass.states.StateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_pass.states.SubScopeSubLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.battle_pass.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.SubScopeSubLayerState"
}

### gui.impl.lobby.battle_pass.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.SubScopeSubLayerState"
}

### gui.impl.lobby.battle_pass.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.SubScopeSubLayerState"
}

### gui.impl.lobby.battle_pass.states.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.battle_pass.states.TankmenBattlePassState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
  ]
}

### gui.impl.lobby.battle_pass.states.TankmenBattlePassState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.TankmenBattlePassState"
}

### gui.impl.lobby.battle_pass.states.TransitionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.battle_pass.states.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.impl.lobby.battle_pass.states.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.impl.lobby.battle_pass.states.ViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.battle_pass.states.ViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.ViewLobbyState"
}

### gui.impl.lobby.battle_pass.states.ViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states.ViewLobbyState"
}

### gui.impl.lobby.battle_pass.states._BattlePassPresenterState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getNavigationDescriptionArgs", 
    "_getNavigationInfos", 
    "_onEntered", 
    "_onExited", 
    "addNavigationTransition", 
    "getNavigationDescription", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.battle_pass.states._BattlePassPresenterState._getNavigationDescriptionArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
}

### gui.impl.lobby.battle_pass.states._BattlePassPresenterState._getNavigationInfos

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
}

### gui.impl.lobby.battle_pass.states._BattlePassPresenterState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
}

### gui.impl.lobby.battle_pass.states._BattlePassPresenterState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
}

### gui.impl.lobby.battle_pass.states._BattlePassPresenterState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
}

### gui.impl.lobby.battle_pass.states._BattlePassPresenterState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
}

### gui.impl.lobby.battle_pass.states._BattlePassPresenterState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
}

### gui.impl.lobby.battle_pass.states._INITIAL_STATE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.battle_pass.states._isHoliday

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states._isHolidayComplete

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states._shouldNavigateToProgression

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.getExtraVideoURL

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.getInfoPageURL

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.getIntroVideoURL

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.isExtraChapterSeen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.isExtraIntroVideoEnabled

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.isExtraVideoShown

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.isIntroEnabled

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.isIntroShown

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.isIntroVideoEnabled

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.isIntroVideoShown

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.isRomanNumberForbidden

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.registerTransitions

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.setExtraChapterSeen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.setExtraVideoShown

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.setIntroVideoShown

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.showBrowserOverlayView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.showIntroView

- Kind: function
- Signature: (callback=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.showOverlayVideo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.states.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.impl.lobby.battle_pass.states.BattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.BattlePassState._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.BattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.BattlePassState.registerStates (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.BattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.BattlePassState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.BattlePassState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.BuyLevelsBattlePassState — INHERITS → gui.impl.lobby.battle_pass.states._BattlePassPresenterState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.BuyPassBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.BuyPassBattlePassState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.BuyPassBattlePassState — INHERITS → gui.impl.lobby.battle_pass.states._BattlePassPresenterState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.BuyPassRewardsBattlePassState — INHERITS → gui.impl.lobby.battle_pass.states._BattlePassPresenterState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__onExtraVideoShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__onIntroShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__onVideoShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__showIntros (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__updateSelectedChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._getNavigationDescriptionArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._getNavigationInfos (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._onExited (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState.compareParams (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState.goTo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState — INHERITS → gui.impl.lobby.battle_pass.states._BattlePassPresenterState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.HijackTransition — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.HijackTransition.execute (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.HijackTransition — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.HijackTransition.getPriority (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.HijackTransition — INHERITS → gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState.goTo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState — INHERITS → gui.impl.lobby.battle_pass.states._BattlePassPresenterState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.states.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.states.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.states.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.states.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.states.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.states.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.states.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.states.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.states.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState.compareParams (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState.getMachine (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState.goBack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState.goTo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState.makeTransition (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState.parentOf (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState.registerStates (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.LobbyState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.PostProgressionBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.PostProgressionBattlePassState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.PostProgressionBattlePassState — INHERITS → gui.impl.lobby.battle_pass.states._BattlePassPresenterState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.ProgressionBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.ProgressionBattlePassState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ProgressionBattlePassState — INHERITS → gui.impl.lobby.battle_pass.states._BattlePassPresenterState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.TankmenBattlePassState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.TankmenBattlePassState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.TankmenBattlePassState — INHERITS → gui.impl.lobby.battle_pass.states._BattlePassPresenterState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.TransitionType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.ViewLobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.ViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ViewLobbyState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states.ViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states._BattlePassPresenterState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states._BattlePassPresenterState._getNavigationDescriptionArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states._BattlePassPresenterState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states._BattlePassPresenterState._getNavigationInfos (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states._BattlePassPresenterState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states._BattlePassPresenterState._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states._BattlePassPresenterState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states._BattlePassPresenterState._onExited (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states._BattlePassPresenterState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states._BattlePassPresenterState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states._BattlePassPresenterState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states._BattlePassPresenterState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states._BattlePassPresenterState — DECLARES_METHOD → gui.impl.lobby.battle_pass.states._BattlePassPresenterState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states._BattlePassPresenterState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.states — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:01Z | runtime_introspection | Read-only REPL inventory: 216 symbols and 189 relationships.
