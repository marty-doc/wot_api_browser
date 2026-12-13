# gui.battle_pass.state_machine.state_machine_helpers runtime API

- Module: gui.battle_pass.state_machine.state_machine_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:28Z
- Symbols: 158
- Resources: 0

## Runtime symbols

### gui.battle_pass.state_machine.state_machine_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "BATTLE_PASS_OFFER_TOKEN_PREFIX", 
    "BATTLE_PASS_TOKEN_3D_STYLE", 
    "BattlePassRewardReason", 
    "EventNotificationCommand", 
    "IBattlePassController", 
    "IOffersDataProvider", 
    "NotificationEvent", 
    "R", 
    "_getOfferByGiftToken", 
    "_isRewardChoiceToken", 
    "_logger", 
    "absolute_import", 
    "defaultEventMethod", 
    "dependency", 
    "getBattlePassPassEntitlementName", 
    "getBattlePassShopEntitlementName", 
    "getOfferTokenByGift", 
    "getStyleInfoForChapter", 
    "isPostProgressionChapter", 
    "isProgressionComplete", 
    "logging", 
    "makeChapterMediaName", 
    "multipleBattlePassPurchasedEventMethod", 
    "needToShowVideo", 
    "packStartEvent", 
    "packToken", 
    "processRewardsToChoose", 
    "range", 
    "separateRewards", 
    "showBattlePass", 
    "typing"
  ]
}

### gui.battle_pass.state_machine.state_machine_helpers.BATTLE_PASS_OFFER_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.battle_pass.state_machine.state_machine_helpers.BATTLE_PASS_TOKEN_3D_STYLE

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.battle_pass.state_machine.state_machine_helpers.BattlePassRewardReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE", 
    "DEFAULT", 
    "INVOICE", 
    "PURCHASE_BATTLE_PASS", 
    "PURCHASE_BATTLE_PASS_LEVELS", 
    "PURCHASE_BATTLE_PASS_MULTIPLE", 
    "PURCHASE_BATTLE_PASS_WITH_LEVELS", 
    "PURCHASE_REASONS", 
    "REASONS_WITH_STARTER_PACK", 
    "SELECT_CHAPTER", 
    "SELECT_REWARD", 
    "STYLE_UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_EventNotificationCommand__event", 
    "execute", 
    "fini", 
    "getEvent", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

### gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand"
}

### gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand"
}

### gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.getEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand"
}

### gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand"
}

### gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController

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

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider"
}

### gui.battle_pass.state_machine.state_machine_helpers.NotificationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_args", 
    "_kwargs", 
    "_method", 
    "isEventSet"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.state_machine.state_machine_helpers.NotificationEvent.isEventSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.NotificationEvent"
}

### gui.battle_pass.state_machine.state_machine_helpers._getOfferByGiftToken

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.state_machine.state_machine_helpers._isRewardChoiceToken

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.state_machine.state_machine_helpers._logger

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

### gui.battle_pass.state_machine.state_machine_helpers.defaultEventMethod

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.state_machine.state_machine_helpers.getBattlePassPassEntitlementName

- Kind: function
- Signature: (season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.state_machine.state_machine_helpers.getBattlePassShopEntitlementName

- Kind: function
- Signature: (season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.state_machine.state_machine_helpers.getOfferTokenByGift

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.state_machine.state_machine_helpers.getStyleInfoForChapter

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.state_machine.state_machine_helpers.isPostProgressionChapter

- Kind: function
- Signature: (chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.state_machine.state_machine_helpers.isProgressionComplete

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.state_machine.state_machine_helpers.makeChapterMediaName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.state_machine.state_machine_helpers.multipleBattlePassPurchasedEventMethod

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.state_machine.state_machine_helpers.needToShowVideo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.state_machine.state_machine_helpers.packStartEvent

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.state_machine.state_machine_helpers.packToken

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.state_machine.state_machine_helpers.processRewardsToChoose

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.state_machine.state_machine_helpers.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.battle_pass.state_machine.state_machine_helpers.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.range"
}

### gui.battle_pass.state_machine.state_machine_helpers.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.range"
}

### gui.battle_pass.state_machine.state_machine_helpers.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.range"
}

### gui.battle_pass.state_machine.state_machine_helpers.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.range"
}

### gui.battle_pass.state_machine.state_machine_helpers.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.range"
}

### gui.battle_pass.state_machine.state_machine_helpers.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.state_machine_helpers.range"
}

### gui.battle_pass.state_machine.state_machine_helpers.separateRewards

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.state_machine.state_machine_helpers.showBattlePass

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.battle_pass.state_machine.state_machine_helpers.BattlePassRewardReason — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.execute (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.fini (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.getEvent (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.getWindow (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand.init (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.EventNotificationCommand — INHERITS → gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.fini (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.init (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.start (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.stop (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.update (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — DECLARES_PROPERTY → gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.battle_pass.state_machine.state_machine_helpers.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.state_machine_helpers.NotificationEvent — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.NotificationEvent.isEventSet (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.NotificationEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.state_machine_helpers.range — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.range._newrange__getitem_slice (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.range — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.range.count (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.range — DECLARES_METHOD → gui.battle_pass.state_machine.state_machine_helpers.range.index (Runtime class dictionary)
- gui.battle_pass.state_machine.state_machine_helpers.range — DECLARES_PROPERTY → gui.battle_pass.state_machine.state_machine_helpers.range.start (Runtime property descriptor)
- gui.battle_pass.state_machine.state_machine_helpers.range — DECLARES_PROPERTY → gui.battle_pass.state_machine.state_machine_helpers.range.step (Runtime property descriptor)
- gui.battle_pass.state_machine.state_machine_helpers.range — DECLARES_PROPERTY → gui.battle_pass.state_machine.state_machine_helpers.range.stop (Runtime property descriptor)
- gui.battle_pass.state_machine.state_machine_helpers.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.battle_pass.state_machine.state_machine_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_pass.state_machine.state_machine_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_pass.state_machine.state_machine_helpers — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_pass.state_machine.state_machine_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:28Z | runtime_introspection | Read-only REPL inventory: 158 symbols and 141 relationships.
