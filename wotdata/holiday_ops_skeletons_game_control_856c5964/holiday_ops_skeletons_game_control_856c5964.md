# holiday_ops.skeletons.game_control runtime API

- Module: holiday_ops.skeletons.game_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:25Z
- Symbols: 148
- Resources: 0

## Runtime symbols

### holiday_ops.skeletons.game_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ICelebrityController", 
    "ICelebritySceneController", 
    "IFestivityController", 
    "IFriendServiceController", 
    "IGFNotificationsController", 
    "IGameController", 
    "IGiftMachineController", 
    "IHolidayOpsController", 
    "IHolidayOpsTriggerHintsController", 
    "IHolidayOpsTutorialController", 
    "absolute_import", 
    "adisp_async", 
    "typing", 
    "wg_async"
  ]
}

### holiday_ops.skeletons.game_control.ICelebrityController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "doActionByCelebActionToken", 
    "getAllReceivedTokens", 
    "getAllTokens", 
    "getCompletedGuestQuestsCount", 
    "isGuestQuestCompleted", 
    "isGuestQuestsCompletedFully", 
    "onCelebActionTokenUpdated", 
    "onCelebCompletedTokensUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.skeletons.game_control.ICelebrityController.doActionByCelebActionToken

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.ICelebrityController"
}

### holiday_ops.skeletons.game_control.ICelebrityController.getAllReceivedTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.ICelebrityController"
}

### holiday_ops.skeletons.game_control.ICelebrityController.getAllTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.ICelebrityController"
}

### holiday_ops.skeletons.game_control.ICelebrityController.getCompletedGuestQuestsCount

- Kind: method
- Signature: (self, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.ICelebrityController"
}

### holiday_ops.skeletons.game_control.ICelebrityController.isGuestQuestCompleted

- Kind: method
- Signature: (self, guestQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.ICelebrityController"
}

### holiday_ops.skeletons.game_control.ICelebrityController.isGuestQuestsCompletedFully

- Kind: method
- Signature: (self, guestNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.ICelebrityController"
}

### holiday_ops.skeletons.game_control.ICelebritySceneController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "completedDayQuestsMask", 
    "completedQuestsCount", 
    "fullyCompletedDayQuestsMask", 
    "fullyCompletedQuestsCount", 
    "hasNewCompletedQuests", 
    "isChallengeCompleted", 
    "isInChallengeView", 
    "marathonQuests", 
    "onEnterChallenge", 
    "onExitChallenge", 
    "onQuestsUpdated", 
    "quests", 
    "questsCount", 
    "tokens"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.skeletons.game_control.ICelebritySceneController.completedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

### holiday_ops.skeletons.game_control.ICelebritySceneController.completedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

### holiday_ops.skeletons.game_control.ICelebritySceneController.fullyCompletedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

### holiday_ops.skeletons.game_control.ICelebritySceneController.fullyCompletedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

### holiday_ops.skeletons.game_control.ICelebritySceneController.hasNewCompletedQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

### holiday_ops.skeletons.game_control.ICelebritySceneController.isChallengeCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

### holiday_ops.skeletons.game_control.ICelebritySceneController.isInChallengeView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

### holiday_ops.skeletons.game_control.ICelebritySceneController.marathonQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

### holiday_ops.skeletons.game_control.ICelebritySceneController.onEnterChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

### holiday_ops.skeletons.game_control.ICelebritySceneController.onExitChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

### holiday_ops.skeletons.game_control.ICelebritySceneController.quests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

### holiday_ops.skeletons.game_control.ICelebritySceneController.questsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

### holiday_ops.skeletons.game_control.ICelebritySceneController.tokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

### holiday_ops.skeletons.game_control.IFestivityController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isEnabled", 
    "onStateChanged", 
    "serverSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.skeletons.game_control.IFestivityController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IFestivityController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.skeletons.game_control.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

### holiday_ops.skeletons.game_control.IGFNotificationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onBattleQueueStateUpdated", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.skeletons.game_control.IGFNotificationsController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IGFNotificationsController"
}

### holiday_ops.skeletons.game_control.IGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.skeletons.game_control.IGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

### holiday_ops.skeletons.game_control.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

### holiday_ops.skeletons.game_control.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

### holiday_ops.skeletons.game_control.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

### holiday_ops.skeletons.game_control.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

### holiday_ops.skeletons.game_control.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

### holiday_ops.skeletons.game_control.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

### holiday_ops.skeletons.game_control.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

### holiday_ops.skeletons.game_control.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

### holiday_ops.skeletons.game_control.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

### holiday_ops.skeletons.game_control.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

### holiday_ops.skeletons.game_control.IGiftMachineController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "canApplyCoin", 
    "canRedButtonPress", 
    "canSkipAnim", 
    "getLootListInfo", 
    "goToBuyState", 
    "isBuyCoinVisited", 
    "isBuyingCoinsAvailable", 
    "isEnable", 
    "isGiftMachineBusy", 
    "machineState", 
    "onBuyStateChanged", 
    "onGoToBuyTokens", 
    "onLootListInfoUpdated", 
    "onLootListInfoWindowStateChanged", 
    "onRedButtonPress", 
    "onRedButtonStateChanged", 
    "onSkipAnimStateChanged", 
    "setInRequestState", 
    "setMachineState", 
    "updateGiftMachineBusyStatus"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.skeletons.game_control.IGiftMachineController.canApplyCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

### holiday_ops.skeletons.game_control.IGiftMachineController.canRedButtonPress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

### holiday_ops.skeletons.game_control.IGiftMachineController.canSkipAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

### holiday_ops.skeletons.game_control.IGiftMachineController.getLootListInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

### holiday_ops.skeletons.game_control.IGiftMachineController.goToBuyState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

### holiday_ops.skeletons.game_control.IGiftMachineController.isBuyCoinVisited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

### holiday_ops.skeletons.game_control.IGiftMachineController.isBuyingCoinsAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

### holiday_ops.skeletons.game_control.IGiftMachineController.isEnable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

### holiday_ops.skeletons.game_control.IGiftMachineController.isGiftMachineBusy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

### holiday_ops.skeletons.game_control.IGiftMachineController.machineState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

### holiday_ops.skeletons.game_control.IGiftMachineController.setInRequestState

- Kind: method
- Signature: (self, isInRequest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

### holiday_ops.skeletons.game_control.IGiftMachineController.setMachineState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

### holiday_ops.skeletons.game_control.IGiftMachineController.updateGiftMachineBusyStatus

- Kind: method
- Signature: (self, isBusy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController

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

### holiday_ops.skeletons.game_control.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "checkForGuestARequirements", 
    "checkForMarketplaceRequirements", 
    "checkForTournamentRequirements", 
    "getActiveMenuTabs", 
    "hide", 
    "onStateChanged", 
    "setActiveSidebarTabs", 
    "triggerHintsState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.checkForGuestARequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.checkForTournamentRequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.getActiveMenuTabs

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.setActiveSidebarTabs

- Kind: method
- Signature: (self, model, menuName, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.triggerHintsState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsTutorialController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "canStartTutorial", 
    "inProgress", 
    "markNameSelected", 
    "moveCameraToOverview", 
    "moveCameraToTop", 
    "onFlybyFinished", 
    "onIntroEnd", 
    "resetCameraToObject", 
    "startIntro"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.canStartTutorial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTutorialController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.inProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTutorialController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.markNameSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTutorialController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.moveCameraToOverview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTutorialController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.moveCameraToTop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTutorialController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.resetCameraToObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTutorialController"
}

### holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.startIntro

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTutorialController"
}

### holiday_ops.skeletons.game_control.adisp_async

- Kind: function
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

- holiday_ops.skeletons.game_control.ICelebrityController — DECLARES_METHOD → holiday_ops.skeletons.game_control.ICelebrityController.doActionByCelebActionToken (Runtime class dictionary)
- holiday_ops.skeletons.game_control.ICelebrityController — DECLARES_METHOD → holiday_ops.skeletons.game_control.ICelebrityController.getAllReceivedTokens (Runtime class dictionary)
- holiday_ops.skeletons.game_control.ICelebrityController — DECLARES_METHOD → holiday_ops.skeletons.game_control.ICelebrityController.getAllTokens (Runtime class dictionary)
- holiday_ops.skeletons.game_control.ICelebrityController — DECLARES_METHOD → holiday_ops.skeletons.game_control.ICelebrityController.getCompletedGuestQuestsCount (Runtime class dictionary)
- holiday_ops.skeletons.game_control.ICelebrityController — DECLARES_METHOD → holiday_ops.skeletons.game_control.ICelebrityController.isGuestQuestCompleted (Runtime class dictionary)
- holiday_ops.skeletons.game_control.ICelebrityController — DECLARES_METHOD → holiday_ops.skeletons.game_control.ICelebrityController.isGuestQuestsCompletedFully (Runtime class dictionary)
- holiday_ops.skeletons.game_control.ICelebrityController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.skeletons.game_control.ICelebritySceneController — DECLARES_METHOD → holiday_ops.skeletons.game_control.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.skeletons.game_control.ICelebritySceneController — DECLARES_METHOD → holiday_ops.skeletons.game_control.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.skeletons.game_control.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.skeletons.game_control.IFestivityController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IFestivityController.isEnabled (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFestivityController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.skeletons.game_control.IGFNotificationsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IGFNotificationsController.selectRandomBattle (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGFNotificationsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.skeletons.game_control.IGameController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IGameController.fini (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IGameController.init (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IGameController.onConnected (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IGameController.onDisconnected (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IGameController.onLobbyInited (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IGameController.onLobbyStarted (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IGameController.onServerReplayEntering (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IGameController.onServerReplayExiting (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.skeletons.game_control.IGiftMachineController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IGiftMachineController.getLootListInfo (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGiftMachineController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IGiftMachineController.goToBuyState (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGiftMachineController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IGiftMachineController.setInRequestState (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGiftMachineController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IGiftMachineController.setMachineState (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGiftMachineController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IGiftMachineController.updateGiftMachineBusyStatus (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IGiftMachineController.canApplyCoin (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IGiftMachineController.canRedButtonPress (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IGiftMachineController.canSkipAnim (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IGiftMachineController.isBuyCoinVisited (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IGiftMachineController.isBuyingCoinsAvailable (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IGiftMachineController.isEnable (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IGiftMachineController.isGiftMachineBusy (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IGiftMachineController.machineState (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IGiftMachineController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.checkForGuestARequirements (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.checkForTournamentRequirements (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.getActiveMenuTabs (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.hide (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.setActiveSidebarTabs (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController — DECLARES_PROPERTY → holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.triggerHintsState (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.skeletons.game_control.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.canStartTutorial (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.inProgress (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.markNameSelected (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.moveCameraToOverview (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.moveCameraToTop (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.resetCameraToObject (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.startIntro (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTutorialController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.skeletons.game_control — IMPORTS → typing (Runtime module namespace reference)
- holiday_ops.skeletons.game_control — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:25Z | runtime_introspection | Read-only REPL inventory: 148 symbols and 148 relationships.
