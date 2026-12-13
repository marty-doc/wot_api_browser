# holiday_ops.notification runtime API

- Module: holiday_ops.notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:23Z
- Symbols: 141
- Resources: 0

## Runtime symbols

### holiday_ops.notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "HOAttached3DRewards", 
    "HOChallengeRewards", 
    "HOFriendResourceReminderListener", 
    "HOGiftMachineAvailableHandler", 
    "HOMarketplaceAvailableHandler", 
    "HOMarketplaceAvailableListener", 
    "HOMasteryRewards", 
    "HONewRewardKit", 
    "HONoFriendResourceReminderListener", 
    "HOPiggyBankMultipleRewards", 
    "HOPiggyBankSingleReward", 
    "HOQuestReward", 
    "HOReceivingAwards", 
    "HOResourceReminderListener", 
    "HOResourcesReminder", 
    "HOSackOwnerReminder", 
    "HOSackOwnerReminderListener", 
    "HOSackRareLoot", 
    "HolidayOpsGFNotificationTemplates", 
    "LootBoxConfigListener", 
    "R", 
    "SackOwnerMissionCompleted", 
    "absolute_import", 
    "actions_handlers", 
    "decorators", 
    "listeners", 
    "registerGamefaceNotifications", 
    "registerHONotifications", 
    "registerNotificationsActionsHandlers", 
    "registerNotificationsListeners"
  ]
}

### holiday_ops.notification.HOAttached3DRewards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_HOAttached3DRewards__customizationService", 
    "_HOAttached3DRewards__gfNotificationController", 
    "_HOAttached3DRewards__onGoToExterior", 
    "_HOAttached3DRewards__onGoToGarage", 
    "_HOAttached3DRewards__prepareRawData", 
    "_HOAttached3DRewards__setRewards", 
    "_HOAttached3DRewards__settingsCore", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_update", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase"
  ]
}

### holiday_ops.notification.HOAttached3DRewards._HOAttached3DRewards__onGoToExterior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

### holiday_ops.notification.HOAttached3DRewards._HOAttached3DRewards__onGoToGarage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

### holiday_ops.notification.HOAttached3DRewards._HOAttached3DRewards__prepareRawData

- Kind: method
- Signature: (rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

### holiday_ops.notification.HOAttached3DRewards._HOAttached3DRewards__setRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

### holiday_ops.notification.HOAttached3DRewards._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

### holiday_ops.notification.HOAttached3DRewards._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

### holiday_ops.notification.HOAttached3DRewards._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

### holiday_ops.notification.HOAttached3DRewards.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

### holiday_ops.notification.HOAttached3DRewards.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

### holiday_ops.notification.HOAttached3DRewards.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

### holiday_ops.notification.HOChallengeRewards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HOChallengeRewards__celebritySceneController", 
    "_HOChallengeRewards__setRewards", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_update", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase"
  ]
}

### holiday_ops.notification.HOChallengeRewards._HOChallengeRewards__setRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOChallengeRewards"
}

### holiday_ops.notification.HOChallengeRewards._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOChallengeRewards"
}

### holiday_ops.notification.HOChallengeRewards._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOChallengeRewards"
}

### holiday_ops.notification.HOChallengeRewards.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOChallengeRewards"
}

### holiday_ops.notification.HOChallengeRewards.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOChallengeRewards"
}

### holiday_ops.notification.HOChallengeRewards.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOChallengeRewards"
}

### holiday_ops.notification.HOFriendResourceReminderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "MSG_ID", 
    "_HOFriendResourceReminderListener__friendController", 
    "_HOFriendResourceReminderListener__friendStateChanged", 
    "_HOFriendResourceReminderListener__hoController", 
    "_HOFriendResourceReminderListener__settingsCore", 
    "_HOFriendResourceReminderListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "createCtx", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### holiday_ops.notification.HOFriendResourceReminderListener._HOFriendResourceReminderListener__friendStateChanged

- Kind: method
- Signature: (self, isDefaultState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOFriendResourceReminderListener"
}

### holiday_ops.notification.HOFriendResourceReminderListener._HOFriendResourceReminderListener__tryNotify

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOFriendResourceReminderListener"
}

### holiday_ops.notification.HOFriendResourceReminderListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOFriendResourceReminderListener"
}

### holiday_ops.notification.HOFriendResourceReminderListener._createNotificationData

- Kind: method
- Signature: (self, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOFriendResourceReminderListener"
}

### holiday_ops.notification.HOFriendResourceReminderListener.createCtx

- Kind: method
- Signature: (res)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOFriendResourceReminderListener"
}

### holiday_ops.notification.HOFriendResourceReminderListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOFriendResourceReminderListener"
}

### holiday_ops.notification.HOFriendResourceReminderListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOFriendResourceReminderListener"
}

### holiday_ops.notification.HOGiftMachineAvailableHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_HOGiftMachineAvailableHandler__friendController", 
    "_HOGiftMachineAvailableHandler__gfNotificationController", 
    "_HOGiftMachineAvailableHandler__giftMachineCtrl", 
    "_HOGiftMachineAvailableHandler__hoController", 
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### holiday_ops.notification.HOGiftMachineAvailableHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOGiftMachineAvailableHandler"
}

### holiday_ops.notification.HOGiftMachineAvailableHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOGiftMachineAvailableHandler"
}

### holiday_ops.notification.HOGiftMachineAvailableHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOGiftMachineAvailableHandler"
}

### holiday_ops.notification.HOMarketplaceAvailableHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_HOMarketplaceAvailableHandler__friendController", 
    "_HOMarketplaceAvailableHandler__gfNotificationController", 
    "_HOMarketplaceAvailableHandler__hoController", 
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### holiday_ops.notification.HOMarketplaceAvailableHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableHandler"
}

### holiday_ops.notification.HOMarketplaceAvailableHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableHandler"
}

### holiday_ops.notification.HOMarketplaceAvailableHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableHandler"
}

### holiday_ops.notification.HOMarketplaceAvailableListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "MSG_ID", 
    "_HOMarketplaceAvailableListener__hoController", 
    "_HOMarketplaceAvailableListener__isMarketplaceAvailable", 
    "_HOMarketplaceAvailableListener__onTokensUpdated", 
    "_HOMarketplaceAvailableListener__tryNotify", 
    "_createDecorator", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### holiday_ops.notification.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__isMarketplaceAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableListener"
}

### holiday_ops.notification.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__onTokensUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableListener"
}

### holiday_ops.notification.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__tryNotify

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableListener"
}

### holiday_ops.notification.HOMarketplaceAvailableListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableListener"
}

### holiday_ops.notification.HOMarketplaceAvailableListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableListener"
}

### holiday_ops.notification.HOMarketplaceAvailableListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableListener"
}

### holiday_ops.notification.HOMasteryRewards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_HOMasteryRewards__setRewards", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "_update", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase"
  ]
}

### holiday_ops.notification.HOMasteryRewards._HOMasteryRewards__setRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOMasteryRewards"
}

### holiday_ops.notification.HOMasteryRewards._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOMasteryRewards"
}

### holiday_ops.notification.HOMasteryRewards._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOMasteryRewards"
}

### holiday_ops.notification.HOMasteryRewards._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOMasteryRewards"
}

### holiday_ops.notification.HOMasteryRewards.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOMasteryRewards"
}

### holiday_ops.notification.HOMasteryRewards.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOMasteryRewards"
}

### holiday_ops.notification.HONewRewardKit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_HONewRewardKit__itemsCache", 
    "_HONewRewardKit__lobbyContext", 
    "_HONewRewardKit__lootBoxesCtrl", 
    "_HONewRewardKit__onClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

### holiday_ops.notification.HONewRewardKit._HONewRewardKit__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HONewRewardKit"
}

### holiday_ops.notification.HONewRewardKit._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HONewRewardKit"
}

### holiday_ops.notification.HONewRewardKit._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HONewRewardKit"
}

### holiday_ops.notification.HONewRewardKit._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HONewRewardKit"
}

### holiday_ops.notification.HONewRewardKit.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HONewRewardKit"
}

### holiday_ops.notification.HONoFriendResourceReminderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "MSG_ID", 
    "_HONoFriendResourceReminderListener__friendController", 
    "_HONoFriendResourceReminderListener__hoController", 
    "_HONoFriendResourceReminderListener__onSwitchView", 
    "_HONoFriendResourceReminderListener__settingsCore", 
    "_HONoFriendResourceReminderListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "createCtx", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### holiday_ops.notification.HONoFriendResourceReminderListener._HONoFriendResourceReminderListener__onSwitchView

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HONoFriendResourceReminderListener"
}

### holiday_ops.notification.HONoFriendResourceReminderListener._HONoFriendResourceReminderListener__tryNotify

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HONoFriendResourceReminderListener"
}

### holiday_ops.notification.HONoFriendResourceReminderListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HONoFriendResourceReminderListener"
}

### holiday_ops.notification.HONoFriendResourceReminderListener._createNotificationData

- Kind: method
- Signature: (self, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HONoFriendResourceReminderListener"
}

### holiday_ops.notification.HONoFriendResourceReminderListener.createCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HONoFriendResourceReminderListener"
}

### holiday_ops.notification.HONoFriendResourceReminderListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HONoFriendResourceReminderListener"
}

### holiday_ops.notification.HONoFriendResourceReminderListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HONoFriendResourceReminderListener"
}

### holiday_ops.notification.HOPiggyBankMultipleRewards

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
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward"
  ]
}

### holiday_ops.notification.HOPiggyBankMultipleRewards._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOPiggyBankMultipleRewards"
}

### holiday_ops.notification.HOPiggyBankMultipleRewards.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOPiggyBankMultipleRewards"
}

### holiday_ops.notification.HOPiggyBankSingleReward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_HOPiggyBankSingleReward__friendsService", 
    "_HOPiggyBankSingleReward__itemsCache", 
    "_HOPiggyBankSingleReward__onGoToFriends", 
    "_HOPiggyBankSingleReward__onStylePreview", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_hasBonusStyle", 
    "_onLoading", 
    "_update", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase"
  ]
}

### holiday_ops.notification.HOPiggyBankSingleReward._HOPiggyBankSingleReward__onGoToFriends

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

### holiday_ops.notification.HOPiggyBankSingleReward._HOPiggyBankSingleReward__onStylePreview

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

### holiday_ops.notification.HOPiggyBankSingleReward._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

### holiday_ops.notification.HOPiggyBankSingleReward._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

### holiday_ops.notification.HOPiggyBankSingleReward._hasBonusStyle

- Kind: method
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

### holiday_ops.notification.HOPiggyBankSingleReward._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

### holiday_ops.notification.HOPiggyBankSingleReward._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

### holiday_ops.notification.HOPiggyBankSingleReward.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

### holiday_ops.notification.HOPiggyBankSingleReward.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

### holiday_ops.notification.HOQuestReward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HOQuestReward__celebrityController", 
    "_HOQuestReward__setRewards", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_update", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase"
  ]
}

### holiday_ops.notification.HOQuestReward._HOQuestReward__setRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOQuestReward"
}

### holiday_ops.notification.HOQuestReward._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOQuestReward"
}

### holiday_ops.notification.HOQuestReward._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOQuestReward"
}

### holiday_ops.notification.HOQuestReward.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOQuestReward"
}

### holiday_ops.notification.HOQuestReward.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOQuestReward"
}

### holiday_ops.notification.HOQuestReward.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOQuestReward"
}

### holiday_ops.notification.HOReceivingAwards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_HOReceivingAwards__getRewardsAwards", 
    "_HOReceivingAwards__itemsCache", 
    "_HOReceivingAwards__processVehicleChange", 
    "_HOReceivingAwards__setRewards", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_onClick", 
    "_onLoading", 
    "_update", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase"
  ]
}

### holiday_ops.notification.HOReceivingAwards._HOReceivingAwards__getRewardsAwards

- Kind: method
- Signature: (self, level, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

### holiday_ops.notification.HOReceivingAwards._HOReceivingAwards__processVehicleChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

### holiday_ops.notification.HOReceivingAwards._HOReceivingAwards__setRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

### holiday_ops.notification.HOReceivingAwards._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

### holiday_ops.notification.HOReceivingAwards._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

### holiday_ops.notification.HOReceivingAwards._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

### holiday_ops.notification.HOReceivingAwards._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

### holiday_ops.notification.HOReceivingAwards._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

### holiday_ops.notification.HOReceivingAwards.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

### holiday_ops.notification.HOReceivingAwards.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

### holiday_ops.notification.HOReceivingAwards.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

### holiday_ops.notification.HOResourceReminderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "MSG_ID", 
    "_HOResourceReminderListener__friendController", 
    "_HOResourceReminderListener__hoController", 
    "_HOResourceReminderListener__settingsCore", 
    "_HOResourceReminderListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "createCtx", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### holiday_ops.notification.HOResourceReminderListener._HOResourceReminderListener__tryNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOResourceReminderListener"
}

### holiday_ops.notification.HOResourceReminderListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOResourceReminderListener"
}

### holiday_ops.notification.HOResourceReminderListener._createNotificationData

- Kind: method
- Signature: (self, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOResourceReminderListener"
}

### holiday_ops.notification.HOResourceReminderListener.createCtx

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOResourceReminderListener"
}

### holiday_ops.notification.HOResourceReminderListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOResourceReminderListener"
}

### holiday_ops.notification.HOResourceReminderListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOResourceReminderListener"
}

### holiday_ops.notification.HOResourcesReminder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_HOResourcesReminder__enterFriendHangar", 
    "_HOResourcesReminder__friendsService", 
    "_HOResourcesReminder__onClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_navigateToNy", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

### holiday_ops.notification.HOResourcesReminder._HOResourcesReminder__enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOResourcesReminder"
}

### holiday_ops.notification.HOResourcesReminder._HOResourcesReminder__onClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOResourcesReminder"
}

### holiday_ops.notification.HOResourcesReminder._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOResourcesReminder"
}

### holiday_ops.notification.HOResourcesReminder._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOResourcesReminder"
}

### holiday_ops.notification.HOResourcesReminder._navigateToNy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOResourcesReminder"
}

### holiday_ops.notification.HOResourcesReminder._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOResourcesReminder"
}

### holiday_ops.notification.HOResourcesReminder.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOResourcesReminder"
}

### holiday_ops.notification.HOSackOwnerReminder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_HOSackOwnerReminder__friendController", 
    "_HOSackOwnerReminder__onClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

### holiday_ops.notification.HOSackOwnerReminder._HOSackOwnerReminder__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminder"
}

### holiday_ops.notification.HOSackOwnerReminder._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminder"
}

### holiday_ops.notification.HOSackOwnerReminder._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminder"
}

### holiday_ops.notification.HOSackOwnerReminder._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminder"
}

### holiday_ops.notification.HOSackOwnerReminder.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOSackOwnerReminder"
}

### holiday_ops.notification.HOSackOwnerReminderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "MSG_ID", 
    "_HOSackOwnerReminderListener__eventsCache", 
    "_HOSackOwnerReminderListener__hoController", 
    "_HOSackOwnerReminderListener__isSackOwnerAvailable", 
    "_HOSackOwnerReminderListener__tryNotify", 
    "_createDecorator", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### holiday_ops.notification.HOSackOwnerReminderListener._HOSackOwnerReminderListener__isSackOwnerAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminderListener"
}

### holiday_ops.notification.HOSackOwnerReminderListener._HOSackOwnerReminderListener__tryNotify

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminderListener"
}

### holiday_ops.notification.HOSackOwnerReminderListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminderListener"
}

### holiday_ops.notification.HOSackOwnerReminderListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminderListener"
}

### holiday_ops.notification.HOSackOwnerReminderListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminderListener"
}

### holiday_ops.notification.HOSackRareLoot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HOSackRareLoot__c11n", 
    "_HOSackRareLoot__getCustomizationItem", 
    "_HOSackRareLoot__getItemTypeID", 
    "_HOSackRareLoot__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

### holiday_ops.notification.HOSackRareLoot._HOSackRareLoot__getCustomizationItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOSackRareLoot"
}

### holiday_ops.notification.HOSackRareLoot._HOSackRareLoot__getItemTypeID

- Kind: method
- Signature: (itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOSackRareLoot"
}

### holiday_ops.notification.HOSackRareLoot._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOSackRareLoot"
}

### holiday_ops.notification.HOSackRareLoot._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.HOSackRareLoot"
}

### holiday_ops.notification.HOSackRareLoot.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOSackRareLoot"
}

### holiday_ops.notification.HolidayOpsGFNotificationTemplates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "HO_ATTACHED_3D_REWARDS", 
    "HO_CHALLENGE_REWARDS", 
    "HO_MASTERY_REWARDS", 
    "HO_NEW_REWARD_KIT", 
    "HO_PIGGY_BANK_MULTIPLE_REWARDS", 
    "HO_PIGGY_BANK_ONE_REWARD", 
    "HO_QUEST_REWARDS", 
    "HO_RECEIVING_AWARDS", 
    "HO_RESOURCES_REMINDER", 
    "HO_SACKS_RARE_LOOT", 
    "HO_SACK_OWNER_MISSION_COMPLETED", 
    "HO_SACK_OWNER_REMINDER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.notification.LootBoxConfigListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LootBoxConfigListener__itemsCache", 
    "_LootBoxConfigListener__lobbyContext", 
    "_LootBoxConfigListener__onServerSettingsChange", 
    "_LootBoxConfigListener__processSettings", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### holiday_ops.notification.LootBoxConfigListener._LootBoxConfigListener__onServerSettingsChange

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.LootBoxConfigListener"
}

### holiday_ops.notification.LootBoxConfigListener._LootBoxConfigListener__processSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.LootBoxConfigListener"
}

### holiday_ops.notification.LootBoxConfigListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.LootBoxConfigListener"
}

### holiday_ops.notification.LootBoxConfigListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.LootBoxConfigListener"
}

### holiday_ops.notification.SackOwnerMissionCompleted

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_SackOwnerMissionCompleted__friendController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

### holiday_ops.notification.SackOwnerMissionCompleted._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.SackOwnerMissionCompleted"
}

### holiday_ops.notification.SackOwnerMissionCompleted.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.SackOwnerMissionCompleted"
}

### holiday_ops.notification.registerGamefaceNotifications

- Kind: function
- Signature: (gamefaceNotifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.notification.registerHONotifications

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.notification.registerNotificationsActionsHandlers

- Kind: function
- Signature: (handlersClasses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.notification.registerNotificationsListeners

- Kind: function
- Signature: (listenerClasses)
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

- holiday_ops.notification.HOAttached3DRewards — DECLARES_METHOD → holiday_ops.notification.HOAttached3DRewards._HOAttached3DRewards__onGoToExterior (Runtime class dictionary)
- holiday_ops.notification.HOAttached3DRewards — DECLARES_METHOD → holiday_ops.notification.HOAttached3DRewards._HOAttached3DRewards__onGoToGarage (Runtime class dictionary)
- holiday_ops.notification.HOAttached3DRewards — DECLARES_METHOD → holiday_ops.notification.HOAttached3DRewards._HOAttached3DRewards__prepareRawData (Runtime class dictionary)
- holiday_ops.notification.HOAttached3DRewards — DECLARES_METHOD → holiday_ops.notification.HOAttached3DRewards._HOAttached3DRewards__setRewards (Runtime class dictionary)
- holiday_ops.notification.HOAttached3DRewards — DECLARES_METHOD → holiday_ops.notification.HOAttached3DRewards._getEvents (Runtime class dictionary)
- holiday_ops.notification.HOAttached3DRewards — DECLARES_METHOD → holiday_ops.notification.HOAttached3DRewards._onLoading (Runtime class dictionary)
- holiday_ops.notification.HOAttached3DRewards — DECLARES_METHOD → holiday_ops.notification.HOAttached3DRewards._update (Runtime class dictionary)
- holiday_ops.notification.HOAttached3DRewards — DECLARES_METHOD → holiday_ops.notification.HOAttached3DRewards.createToolTip (Runtime class dictionary)
- holiday_ops.notification.HOAttached3DRewards — DECLARES_METHOD → holiday_ops.notification.HOAttached3DRewards.createToolTipContent (Runtime class dictionary)
- holiday_ops.notification.HOAttached3DRewards — DECLARES_PROPERTY → holiday_ops.notification.HOAttached3DRewards.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOAttached3DRewards — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.notification.HOChallengeRewards — DECLARES_METHOD → holiday_ops.notification.HOChallengeRewards._HOChallengeRewards__setRewards (Runtime class dictionary)
- holiday_ops.notification.HOChallengeRewards — DECLARES_METHOD → holiday_ops.notification.HOChallengeRewards._onLoading (Runtime class dictionary)
- holiday_ops.notification.HOChallengeRewards — DECLARES_METHOD → holiday_ops.notification.HOChallengeRewards._update (Runtime class dictionary)
- holiday_ops.notification.HOChallengeRewards — DECLARES_METHOD → holiday_ops.notification.HOChallengeRewards.createToolTip (Runtime class dictionary)
- holiday_ops.notification.HOChallengeRewards — DECLARES_METHOD → holiday_ops.notification.HOChallengeRewards.createToolTipContent (Runtime class dictionary)
- holiday_ops.notification.HOChallengeRewards — DECLARES_PROPERTY → holiday_ops.notification.HOChallengeRewards.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOChallengeRewards — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.notification.HOFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HOFriendResourceReminderListener._HOFriendResourceReminderListener__friendStateChanged (Runtime class dictionary)
- holiday_ops.notification.HOFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HOFriendResourceReminderListener._HOFriendResourceReminderListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.HOFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HOFriendResourceReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.HOFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HOFriendResourceReminderListener._createNotificationData (Runtime class dictionary)
- holiday_ops.notification.HOFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HOFriendResourceReminderListener.createCtx (Runtime class dictionary)
- holiday_ops.notification.HOFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HOFriendResourceReminderListener.start (Runtime class dictionary)
- holiday_ops.notification.HOFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HOFriendResourceReminderListener.stop (Runtime class dictionary)
- holiday_ops.notification.HOFriendResourceReminderListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.HOGiftMachineAvailableHandler — DECLARES_METHOD → holiday_ops.notification.HOGiftMachineAvailableHandler.getActions (Runtime class dictionary)
- holiday_ops.notification.HOGiftMachineAvailableHandler — DECLARES_METHOD → holiday_ops.notification.HOGiftMachineAvailableHandler.getNotType (Runtime class dictionary)
- holiday_ops.notification.HOGiftMachineAvailableHandler — DECLARES_METHOD → holiday_ops.notification.HOGiftMachineAvailableHandler.handleAction (Runtime class dictionary)
- holiday_ops.notification.HOGiftMachineAvailableHandler — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.notification.HOGiftMachineAvailableHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- holiday_ops.notification.HOMarketplaceAvailableHandler — DECLARES_METHOD → holiday_ops.notification.HOMarketplaceAvailableHandler.getActions (Runtime class dictionary)
- holiday_ops.notification.HOMarketplaceAvailableHandler — DECLARES_METHOD → holiday_ops.notification.HOMarketplaceAvailableHandler.getNotType (Runtime class dictionary)
- holiday_ops.notification.HOMarketplaceAvailableHandler — DECLARES_METHOD → holiday_ops.notification.HOMarketplaceAvailableHandler.handleAction (Runtime class dictionary)
- holiday_ops.notification.HOMarketplaceAvailableHandler — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.notification.HOMarketplaceAvailableHandler — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- holiday_ops.notification.HOMarketplaceAvailableListener — DECLARES_METHOD → holiday_ops.notification.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__isMarketplaceAvailable (Runtime class dictionary)
- holiday_ops.notification.HOMarketplaceAvailableListener — DECLARES_METHOD → holiday_ops.notification.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__onTokensUpdated (Runtime class dictionary)
- holiday_ops.notification.HOMarketplaceAvailableListener — DECLARES_METHOD → holiday_ops.notification.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.HOMarketplaceAvailableListener — DECLARES_METHOD → holiday_ops.notification.HOMarketplaceAvailableListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.HOMarketplaceAvailableListener — DECLARES_METHOD → holiday_ops.notification.HOMarketplaceAvailableListener.start (Runtime class dictionary)
- holiday_ops.notification.HOMarketplaceAvailableListener — DECLARES_METHOD → holiday_ops.notification.HOMarketplaceAvailableListener.stop (Runtime class dictionary)
- holiday_ops.notification.HOMarketplaceAvailableListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.HOMasteryRewards — DECLARES_METHOD → holiday_ops.notification.HOMasteryRewards._HOMasteryRewards__setRewards (Runtime class dictionary)
- holiday_ops.notification.HOMasteryRewards — DECLARES_METHOD → holiday_ops.notification.HOMasteryRewards._finalize (Runtime class dictionary)
- holiday_ops.notification.HOMasteryRewards — DECLARES_METHOD → holiday_ops.notification.HOMasteryRewards._onLoading (Runtime class dictionary)
- holiday_ops.notification.HOMasteryRewards — DECLARES_METHOD → holiday_ops.notification.HOMasteryRewards._update (Runtime class dictionary)
- holiday_ops.notification.HOMasteryRewards — DECLARES_METHOD → holiday_ops.notification.HOMasteryRewards.createToolTip (Runtime class dictionary)
- holiday_ops.notification.HOMasteryRewards — DECLARES_PROPERTY → holiday_ops.notification.HOMasteryRewards.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOMasteryRewards — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.notification.HONewRewardKit — DECLARES_METHOD → holiday_ops.notification.HONewRewardKit._HONewRewardKit__onClick (Runtime class dictionary)
- holiday_ops.notification.HONewRewardKit — DECLARES_METHOD → holiday_ops.notification.HONewRewardKit._canNavigate (Runtime class dictionary)
- holiday_ops.notification.HONewRewardKit — DECLARES_METHOD → holiday_ops.notification.HONewRewardKit._getEvents (Runtime class dictionary)
- holiday_ops.notification.HONewRewardKit — DECLARES_METHOD → holiday_ops.notification.HONewRewardKit._update (Runtime class dictionary)
- holiday_ops.notification.HONewRewardKit — DECLARES_PROPERTY → holiday_ops.notification.HONewRewardKit.viewModel (Runtime property descriptor)
- holiday_ops.notification.HONewRewardKit — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.notification.HONoFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HONoFriendResourceReminderListener._HONoFriendResourceReminderListener__onSwitchView (Runtime class dictionary)
- holiday_ops.notification.HONoFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HONoFriendResourceReminderListener._HONoFriendResourceReminderListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.HONoFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HONoFriendResourceReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.HONoFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HONoFriendResourceReminderListener._createNotificationData (Runtime class dictionary)
- holiday_ops.notification.HONoFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HONoFriendResourceReminderListener.createCtx (Runtime class dictionary)
- holiday_ops.notification.HONoFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HONoFriendResourceReminderListener.start (Runtime class dictionary)
- holiday_ops.notification.HONoFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HONoFriendResourceReminderListener.stop (Runtime class dictionary)
- holiday_ops.notification.HONoFriendResourceReminderListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.HOPiggyBankMultipleRewards — DECLARES_METHOD → holiday_ops.notification.HOPiggyBankMultipleRewards._update (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankMultipleRewards — DECLARES_PROPERTY → holiday_ops.notification.HOPiggyBankMultipleRewards.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOPiggyBankMultipleRewards — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward (Runtime class __bases__)
- holiday_ops.notification.HOPiggyBankSingleReward — DECLARES_METHOD → holiday_ops.notification.HOPiggyBankSingleReward._HOPiggyBankSingleReward__onGoToFriends (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankSingleReward — DECLARES_METHOD → holiday_ops.notification.HOPiggyBankSingleReward._HOPiggyBankSingleReward__onStylePreview (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankSingleReward — DECLARES_METHOD → holiday_ops.notification.HOPiggyBankSingleReward._canNavigate (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankSingleReward — DECLARES_METHOD → holiday_ops.notification.HOPiggyBankSingleReward._getEvents (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankSingleReward — DECLARES_METHOD → holiday_ops.notification.HOPiggyBankSingleReward._hasBonusStyle (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankSingleReward — DECLARES_METHOD → holiday_ops.notification.HOPiggyBankSingleReward._onLoading (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankSingleReward — DECLARES_METHOD → holiday_ops.notification.HOPiggyBankSingleReward._update (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankSingleReward — DECLARES_METHOD → holiday_ops.notification.HOPiggyBankSingleReward.createToolTip (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankSingleReward — DECLARES_PROPERTY → holiday_ops.notification.HOPiggyBankSingleReward.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOPiggyBankSingleReward — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.notification.HOQuestReward — DECLARES_METHOD → holiday_ops.notification.HOQuestReward._HOQuestReward__setRewards (Runtime class dictionary)
- holiday_ops.notification.HOQuestReward — DECLARES_METHOD → holiday_ops.notification.HOQuestReward._onLoading (Runtime class dictionary)
- holiday_ops.notification.HOQuestReward — DECLARES_METHOD → holiday_ops.notification.HOQuestReward._update (Runtime class dictionary)
- holiday_ops.notification.HOQuestReward — DECLARES_METHOD → holiday_ops.notification.HOQuestReward.createToolTip (Runtime class dictionary)
- holiday_ops.notification.HOQuestReward — DECLARES_METHOD → holiday_ops.notification.HOQuestReward.createToolTipContent (Runtime class dictionary)
- holiday_ops.notification.HOQuestReward — DECLARES_PROPERTY → holiday_ops.notification.HOQuestReward.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOQuestReward — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.notification.HOReceivingAwards — DECLARES_METHOD → holiday_ops.notification.HOReceivingAwards._HOReceivingAwards__getRewardsAwards (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards — DECLARES_METHOD → holiday_ops.notification.HOReceivingAwards._HOReceivingAwards__processVehicleChange (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards — DECLARES_METHOD → holiday_ops.notification.HOReceivingAwards._HOReceivingAwards__setRewards (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards — DECLARES_METHOD → holiday_ops.notification.HOReceivingAwards._canNavigate (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards — DECLARES_METHOD → holiday_ops.notification.HOReceivingAwards._getEvents (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards — DECLARES_METHOD → holiday_ops.notification.HOReceivingAwards._onClick (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards — DECLARES_METHOD → holiday_ops.notification.HOReceivingAwards._onLoading (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards — DECLARES_METHOD → holiday_ops.notification.HOReceivingAwards._update (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards — DECLARES_METHOD → holiday_ops.notification.HOReceivingAwards.createToolTip (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards — DECLARES_METHOD → holiday_ops.notification.HOReceivingAwards.createToolTipContent (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards — DECLARES_PROPERTY → holiday_ops.notification.HOReceivingAwards.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOReceivingAwards — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.notification.HOResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HOResourceReminderListener._HOResourceReminderListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.HOResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HOResourceReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.HOResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HOResourceReminderListener._createNotificationData (Runtime class dictionary)
- holiday_ops.notification.HOResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HOResourceReminderListener.createCtx (Runtime class dictionary)
- holiday_ops.notification.HOResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HOResourceReminderListener.start (Runtime class dictionary)
- holiday_ops.notification.HOResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.HOResourceReminderListener.stop (Runtime class dictionary)
- holiday_ops.notification.HOResourceReminderListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.HOResourcesReminder — DECLARES_METHOD → holiday_ops.notification.HOResourcesReminder._HOResourcesReminder__enterFriendHangar (Runtime class dictionary)
- holiday_ops.notification.HOResourcesReminder — DECLARES_METHOD → holiday_ops.notification.HOResourcesReminder._HOResourcesReminder__onClick (Runtime class dictionary)
- holiday_ops.notification.HOResourcesReminder — DECLARES_METHOD → holiday_ops.notification.HOResourcesReminder._canNavigate (Runtime class dictionary)
- holiday_ops.notification.HOResourcesReminder — DECLARES_METHOD → holiday_ops.notification.HOResourcesReminder._getEvents (Runtime class dictionary)
- holiday_ops.notification.HOResourcesReminder — DECLARES_METHOD → holiday_ops.notification.HOResourcesReminder._navigateToNy (Runtime class dictionary)
- holiday_ops.notification.HOResourcesReminder — DECLARES_METHOD → holiday_ops.notification.HOResourcesReminder._update (Runtime class dictionary)
- holiday_ops.notification.HOResourcesReminder — DECLARES_PROPERTY → holiday_ops.notification.HOResourcesReminder.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOResourcesReminder — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.notification.HOSackOwnerReminderListener — DECLARES_METHOD → holiday_ops.notification.HOSackOwnerReminderListener._HOSackOwnerReminderListener__isSackOwnerAvailable (Runtime class dictionary)
- holiday_ops.notification.HOSackOwnerReminderListener — DECLARES_METHOD → holiday_ops.notification.HOSackOwnerReminderListener._HOSackOwnerReminderListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.HOSackOwnerReminderListener — DECLARES_METHOD → holiday_ops.notification.HOSackOwnerReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.HOSackOwnerReminderListener — DECLARES_METHOD → holiday_ops.notification.HOSackOwnerReminderListener.start (Runtime class dictionary)
- holiday_ops.notification.HOSackOwnerReminderListener — DECLARES_METHOD → holiday_ops.notification.HOSackOwnerReminderListener.stop (Runtime class dictionary)
- holiday_ops.notification.HOSackOwnerReminderListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.HOSackOwnerReminder — DECLARES_METHOD → holiday_ops.notification.HOSackOwnerReminder._HOSackOwnerReminder__onClick (Runtime class dictionary)
- holiday_ops.notification.HOSackOwnerReminder — DECLARES_METHOD → holiday_ops.notification.HOSackOwnerReminder._canNavigate (Runtime class dictionary)
- holiday_ops.notification.HOSackOwnerReminder — DECLARES_METHOD → holiday_ops.notification.HOSackOwnerReminder._getEvents (Runtime class dictionary)
- holiday_ops.notification.HOSackOwnerReminder — DECLARES_METHOD → holiday_ops.notification.HOSackOwnerReminder._update (Runtime class dictionary)
- holiday_ops.notification.HOSackOwnerReminder — DECLARES_PROPERTY → holiday_ops.notification.HOSackOwnerReminder.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOSackOwnerReminder — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.notification.HOSackRareLoot — DECLARES_METHOD → holiday_ops.notification.HOSackRareLoot._HOSackRareLoot__getCustomizationItem (Runtime class dictionary)
- holiday_ops.notification.HOSackRareLoot — DECLARES_METHOD → holiday_ops.notification.HOSackRareLoot._HOSackRareLoot__getItemTypeID (Runtime class dictionary)
- holiday_ops.notification.HOSackRareLoot — DECLARES_METHOD → holiday_ops.notification.HOSackRareLoot._finalize (Runtime class dictionary)
- holiday_ops.notification.HOSackRareLoot — DECLARES_METHOD → holiday_ops.notification.HOSackRareLoot._update (Runtime class dictionary)
- holiday_ops.notification.HOSackRareLoot — DECLARES_PROPERTY → holiday_ops.notification.HOSackRareLoot.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOSackRareLoot — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.notification.HolidayOpsGFNotificationTemplates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.notification.LootBoxConfigListener — DECLARES_METHOD → holiday_ops.notification.LootBoxConfigListener._LootBoxConfigListener__onServerSettingsChange (Runtime class dictionary)
- holiday_ops.notification.LootBoxConfigListener — DECLARES_METHOD → holiday_ops.notification.LootBoxConfigListener._LootBoxConfigListener__processSettings (Runtime class dictionary)
- holiday_ops.notification.LootBoxConfigListener — DECLARES_METHOD → holiday_ops.notification.LootBoxConfigListener.start (Runtime class dictionary)
- holiday_ops.notification.LootBoxConfigListener — DECLARES_METHOD → holiday_ops.notification.LootBoxConfigListener.stop (Runtime class dictionary)
- holiday_ops.notification.LootBoxConfigListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- holiday_ops.notification.SackOwnerMissionCompleted — DECLARES_METHOD → holiday_ops.notification.SackOwnerMissionCompleted._update (Runtime class dictionary)
- holiday_ops.notification.SackOwnerMissionCompleted — DECLARES_PROPERTY → holiday_ops.notification.SackOwnerMissionCompleted.viewModel (Runtime property descriptor)
- holiday_ops.notification.SackOwnerMissionCompleted — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.notification — IMPORTS → holiday_ops.notification.actions_handlers (Runtime module namespace reference)
- holiday_ops.notification — IMPORTS → holiday_ops.notification.decorators (Runtime module namespace reference)
- holiday_ops.notification — IMPORTS → holiday_ops.notification.listeners (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:23Z | runtime_introspection | Read-only REPL inventory: 141 symbols and 141 relationships.
