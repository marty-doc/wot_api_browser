# holiday_ops.messenger runtime API

- Module: holiday_ops.messenger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:22Z
- Symbols: 111
- Resources: 0

## Runtime symbols

### holiday_ops.messenger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ChallengeProgressionRewardFormatter", 
    "HOBattleResultsFormatter", 
    "HOCelebrityGuestQuestRewardFormatter", 
    "HOCollectingFormatter", 
    "HOCollectionRewardFormatter", 
    "HOCurrencyFinancialOperationFormatter", 
    "HOErrorNotificationFormatter", 
    "HOEventFormatter", 
    "HOInvoiceReceivedFormatter", 
    "HOLevelUpRewardFormatter", 
    "HOLootBoxSystemAchievesFormatter", 
    "HOPiggyBankRewardFormatter", 
    "HOResourcesConvertedFormatter", 
    "HOSackBoughtFormatter", 
    "HOTokenQuestsFormatter", 
    "IHolidayOpsController", 
    "MasteryPurchasedFormatter", 
    "NewYearLootBoxes", 
    "SackBundleRewardsFormatter", 
    "_MSG", 
    "_SM_TYPE", 
    "_isHOLootBoxEvent", 
    "absolute_import", 
    "dependency", 
    "formatters", 
    "m_constants", 
    "registerHOFormatters", 
    "registerLootBoxSystemFormatter", 
    "registerMessengerClientFormatter", 
    "registerMessengerServerFormatter", 
    "registerTokenQuestsSubFormatters"
  ]
}

### holiday_ops.messenger.ChallengeProgressionRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ChallengeProgressionRewardFormatter__MARATHON_MASTERY_PREFIX", 
    "_ChallengeProgressionRewardFormatter__MESSAGE_TEMPLATE", 
    "_ChallengeProgressionRewardFormatter__QUEST_PREFIX", 
    "_ChallengeProgressionRewardFormatter__celebritySceneController", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

### holiday_ops.messenger.ChallengeProgressionRewardFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.ChallengeProgressionRewardFormatter"
}

### holiday_ops.messenger.ChallengeProgressionRewardFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.ChallengeProgressionRewardFormatter"
}

### holiday_ops.messenger.HOBattleResultsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOBattleResultsFormatter__celebritySceneController", 
    "_formatMessages", 
    "_getAdditionalBonusValue", 
    "getCelebrityMasteryRewardMessage", 
    "getCelebrityRewardsMessages"
  ], 
  "bases": [
    "messenger.formatters.service_channel.BattleResultsFormatter"
  ]
}

### holiday_ops.messenger.HOBattleResultsFormatter._formatMessages

- Kind: method
- Signature: (self, message, arenaType, arenaCreateTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOBattleResultsFormatter"
}

### holiday_ops.messenger.HOBattleResultsFormatter._getAdditionalBonusValue

- Kind: method
- Signature: (self, detailedRewards, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOBattleResultsFormatter"
}

### holiday_ops.messenger.HOBattleResultsFormatter.getCelebrityMasteryRewardMessage

- Kind: method
- Signature: (self, fullRewardRawBonuses, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOBattleResultsFormatter"
}

### holiday_ops.messenger.HOBattleResultsFormatter.getCelebrityRewardsMessages

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOBattleResultsFormatter"
}

### holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_HOCelebrityGuestQuestRewardFormatter__getPriorityLevel", 
    "_TEMPLATE_NAME", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter._HOCelebrityGuestQuestRewardFormatter__getPriorityLevel

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter"
}

### holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter.format

- Kind: method
- Signature: (self, message, *auxData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter"
}

### holiday_ops.messenger.HOCollectingFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOCollectingFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.HOCollectingFormatter.format

- Kind: method
- Signature: (self, message, auxData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOCollectingFormatter"
}

### holiday_ops.messenger.HOCollectionRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOCollectionRewardFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.HOCollectionRewardFormatter.format

- Kind: method
- Signature: (self, message, auxData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOCollectionRewardFormatter"
}

### holiday_ops.messenger.HOCurrencyFinancialOperationFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOCurrencyFinancialOperationFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.HOCurrencyFinancialOperationFormatter.format

- Kind: method
- Signature: (self, message, auxData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOCurrencyFinancialOperationFormatter"
}

### holiday_ops.messenger.HOErrorNotificationFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOErrorNotificationFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.HOErrorNotificationFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOErrorNotificationFormatter"
}

### holiday_ops.messenger.HOEventFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getGuiSettings"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ClientSysMessageFormatter"
  ]
}

### holiday_ops.messenger.HOEventFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOEventFormatter"
}

### holiday_ops.messenger.HOInvoiceReceivedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_HOInvoiceReceivedFormatter__packToys", 
    "_composeOperations", 
    "getToysString"
  ], 
  "bases": [
    "messenger.formatters.service_channel.InvoiceReceivedFormatter"
  ]
}

### holiday_ops.messenger.HOInvoiceReceivedFormatter._HOInvoiceReceivedFormatter__packToys

- Kind: method
- Signature: (data, template)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOInvoiceReceivedFormatter"
}

### holiday_ops.messenger.HOInvoiceReceivedFormatter._composeOperations

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOInvoiceReceivedFormatter"
}

### holiday_ops.messenger.HOInvoiceReceivedFormatter.getToysString

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOInvoiceReceivedFormatter"
}

### holiday_ops.messenger.HOLevelUpRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_deleteColorAndFontAccentuation", 
    "_eventsCache", 
    "_getTemplateName", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

### holiday_ops.messenger.HOLevelUpRewardFormatter._deleteColorAndFontAccentuation

- Kind: method
- Signature: (cls, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOLevelUpRewardFormatter"
}

### holiday_ops.messenger.HOLevelUpRewardFormatter._getTemplateName

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOLevelUpRewardFormatter"
}

### holiday_ops.messenger.HOLevelUpRewardFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOLevelUpRewardFormatter"
}

### holiday_ops.messenger.HOLevelUpRewardFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOLevelUpRewardFormatter"
}

### holiday_ops.messenger.HOLootBoxSystemAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getFormattedAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.LootBoxSystemAchievesFormatter"
  ]
}

### holiday_ops.messenger.HOLootBoxSystemAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOLootBoxSystemAchievesFormatter"
}

### holiday_ops.messenger.HOPiggyBankRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_eventsCache", 
    "_hoController", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

### holiday_ops.messenger.HOPiggyBankRewardFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOPiggyBankRewardFormatter"
}

### holiday_ops.messenger.HOPiggyBankRewardFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOPiggyBankRewardFormatter"
}

### holiday_ops.messenger.HOResourcesConvertedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOResourcesConvertedFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.HOResourcesConvertedFormatter.format

- Kind: method
- Signature: (self, message, auxData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOResourcesConvertedFormatter"
}

### holiday_ops.messenger.HOSackBoughtFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_HOSackBoughtFormatter__TEMPLATE_CREDITS", 
    "_HOSackBoughtFormatter__TEMPLATE_GOLD", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.HOSackBoughtFormatter.format

- Kind: method
- Signature: (self, message, auxData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.HOSackBoughtFormatter"
}

### holiday_ops.messenger.HOTokenQuestsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.TokenQuestsFormatter"
  ]
}

### holiday_ops.messenger.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.messenger.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.IHolidayOpsController"
}

### holiday_ops.messenger.MasteryPurchasedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_MasteryPurchasedFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.MasteryPurchasedFormatter.format

- Kind: method
- Signature: (self, message, auxData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.MasteryPurchasedFormatter"
}

### holiday_ops.messenger.NewYearLootBoxes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PREMIUM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.messenger.SackBundleRewardsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SackBundleRewardsFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.SackBundleRewardsFormatter.format

- Kind: method
- Signature: (self, message, auxData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.SackBundleRewardsFormatter"
}

### holiday_ops.messenger._MSG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### holiday_ops.messenger._isHOLootBoxEvent

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.registerHOFormatters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.registerLootBoxSystemFormatter

- Kind: function
- Signature: (validator, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.registerMessengerClientFormatter

- Kind: function
- Signature: (msgType, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.registerMessengerServerFormatter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.registerTokenQuestsSubFormatters

- Kind: function
- Signature: (formatters)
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

- holiday_ops.messenger.ChallengeProgressionRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.ChallengeProgressionRewardFormatter._isQuestOfThisGroup (Runtime class dictionary)
- holiday_ops.messenger.ChallengeProgressionRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.ChallengeProgressionRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.ChallengeProgressionRewardFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOBattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.HOBattleResultsFormatter._formatMessages (Runtime class dictionary)
- holiday_ops.messenger.HOBattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.HOBattleResultsFormatter._getAdditionalBonusValue (Runtime class dictionary)
- holiday_ops.messenger.HOBattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.HOBattleResultsFormatter.getCelebrityMasteryRewardMessage (Runtime class dictionary)
- holiday_ops.messenger.HOBattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.HOBattleResultsFormatter.getCelebrityRewardsMessages (Runtime class dictionary)
- holiday_ops.messenger.HOBattleResultsFormatter — INHERITS → messenger.formatters.service_channel.BattleResultsFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter._HOCelebrityGuestQuestRewardFormatter__getPriorityLevel (Runtime class dictionary)
- holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOCelebrityGuestQuestRewardFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOCollectingFormatter — DECLARES_METHOD → holiday_ops.messenger.HOCollectingFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOCollectingFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOCollectionRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.HOCollectionRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOCollectionRewardFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOCurrencyFinancialOperationFormatter — DECLARES_METHOD → holiday_ops.messenger.HOCurrencyFinancialOperationFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOCurrencyFinancialOperationFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOErrorNotificationFormatter — DECLARES_METHOD → holiday_ops.messenger.HOErrorNotificationFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOErrorNotificationFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOEventFormatter — DECLARES_METHOD → holiday_ops.messenger.HOEventFormatter._getGuiSettings (Runtime class dictionary)
- holiday_ops.messenger.HOEventFormatter — INHERITS → messenger.formatters.service_channel.ClientSysMessageFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOInvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.HOInvoiceReceivedFormatter._HOInvoiceReceivedFormatter__packToys (Runtime class dictionary)
- holiday_ops.messenger.HOInvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.HOInvoiceReceivedFormatter._composeOperations (Runtime class dictionary)
- holiday_ops.messenger.HOInvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.HOInvoiceReceivedFormatter.getToysString (Runtime class dictionary)
- holiday_ops.messenger.HOInvoiceReceivedFormatter — INHERITS → messenger.formatters.service_channel.InvoiceReceivedFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOLevelUpRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.HOLevelUpRewardFormatter._deleteColorAndFontAccentuation (Runtime class dictionary)
- holiday_ops.messenger.HOLevelUpRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.HOLevelUpRewardFormatter._getTemplateName (Runtime class dictionary)
- holiday_ops.messenger.HOLevelUpRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.HOLevelUpRewardFormatter._isQuestOfThisGroup (Runtime class dictionary)
- holiday_ops.messenger.HOLevelUpRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.HOLevelUpRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOLevelUpRewardFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOLootBoxSystemAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.HOLootBoxSystemAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- holiday_ops.messenger.HOLootBoxSystemAchievesFormatter — INHERITS → messenger.formatters.service_channel.LootBoxSystemAchievesFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOPiggyBankRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.HOPiggyBankRewardFormatter._isQuestOfThisGroup (Runtime class dictionary)
- holiday_ops.messenger.HOPiggyBankRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.HOPiggyBankRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOPiggyBankRewardFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOResourcesConvertedFormatter — DECLARES_METHOD → holiday_ops.messenger.HOResourcesConvertedFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOResourcesConvertedFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOSackBoughtFormatter — DECLARES_METHOD → holiday_ops.messenger.HOSackBoughtFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.HOSackBoughtFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.HOTokenQuestsFormatter — INHERITS → messenger.formatters.service_channel.TokenQuestsFormatter (Runtime class __bases__)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.messenger.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.messenger.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.messenger.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.messenger.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.messenger.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.messenger.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.messenger.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.messenger.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.messenger.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.messenger.MasteryPurchasedFormatter — DECLARES_METHOD → holiday_ops.messenger.MasteryPurchasedFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.MasteryPurchasedFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.NewYearLootBoxes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.messenger.SackBundleRewardsFormatter — DECLARES_METHOD → holiday_ops.messenger.SackBundleRewardsFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.SackBundleRewardsFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger._MSG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops.messenger._MSG — INHERITS → messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- holiday_ops.messenger — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.messenger — IMPORTS → holiday_ops.messenger.formatters (Runtime module namespace reference)
- holiday_ops.messenger — IMPORTS → holiday_ops.messenger.m_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:22Z | runtime_introspection | Read-only REPL inventory: 111 symbols and 108 relationships.
