# comp7.notification.listeners runtime API

- Module: comp7.notification.listeners
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:18Z
- Symbols: 226
- Resources: 0

## Runtime symbols

### comp7.notification.listeners

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "AccountSettings", 
    "BaseReminderListener", 
    "COMP7_BOND_EQUIPMENT_REMINDER_SHOWN_TIMESTAMP", 
    "COMP7_LAST_MASKOT_WITH_SEEN_REWARD", 
    "COMP7_LAST_SEASON_WITH_SEEN_REWARD", 
    "COMP7_MASKOT_ID", 
    "Comp7BondEquipmentDecorator", 
    "Comp7OfferTokenListener", 
    "Comp7RewardsSelectionView", 
    "IComp7Controller", 
    "IGuiLoader", 
    "MessageDecorator", 
    "NOTIFICATION_TYPE", 
    "Notifiable", 
    "NotificationData", 
    "NotificationPriorityLevel", 
    "R", 
    "SimpleNotifier", 
    "TokensRewardsView", 
    "ViewStatus", 
    "YearlyRewardsView", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_clientUpdateManager", 
    "hasAvailableOfferTokens", 
    "partial", 
    "time_utils"
  ]
}

### comp7.notification.listeners.AccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.notification.listeners.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

### comp7.notification.listeners.BaseReminderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_cmpNotifications", 
    "_createDecorator", 
    "_createNotificationData", 
    "_getNotificationId", 
    "_getNotificationType", 
    "_notify", 
    "_notifyOrRemove", 
    "_removeNotification"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### comp7.notification.listeners.BaseReminderListener._cmpNotifications

- Kind: method
- Signature: (self, new, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.BaseReminderListener"
}

### comp7.notification.listeners.BaseReminderListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.BaseReminderListener"
}

### comp7.notification.listeners.BaseReminderListener._createNotificationData

- Kind: method
- Signature: (self, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.BaseReminderListener"
}

### comp7.notification.listeners.BaseReminderListener._getNotificationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.BaseReminderListener"
}

### comp7.notification.listeners.BaseReminderListener._getNotificationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.BaseReminderListener"
}

### comp7.notification.listeners.BaseReminderListener._notify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.BaseReminderListener"
}

### comp7.notification.listeners.BaseReminderListener._notifyOrRemove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.BaseReminderListener"
}

### comp7.notification.listeners.BaseReminderListener._removeNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.BaseReminderListener"
}

### comp7.notification.listeners.COMP7_BOND_EQUIPMENT_REMINDER_SHOWN_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.notification.listeners.COMP7_LAST_MASKOT_WITH_SEEN_REWARD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.notification.listeners.COMP7_LAST_SEASON_WITH_SEEN_REWARD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.notification.listeners.COMP7_MASKOT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7BondEquipmentDecorator__comp7Controller", 
    "_Comp7BondEquipmentDecorator__getButtonState", 
    "_Comp7BondEquipmentDecorator__itemsCache", 
    "_Comp7BondEquipmentDecorator__onItemsSyncCompleted", 
    "_Comp7BondEquipmentDecorator__updateEntityButtons", 
    "_make", 
    "clear", 
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__getButtonState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__onItemsSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator.isPinned

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

### comp7.notification.listeners.Comp7OfferTokenListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Comp7OfferTokenListener__ENTITY_ID", 
    "_Comp7OfferTokenListener__TEMPLATE", 
    "_Comp7OfferTokenListener__TYPE", 
    "_Comp7OfferTokenListener__addNotifier", 
    "_Comp7OfferTokenListener__comp7Controller", 
    "_Comp7OfferTokenListener__getTimeToStart", 
    "_Comp7OfferTokenListener__guiLoader", 
    "_Comp7OfferTokenListener__noNoftifyRewardSelectionViews", 
    "_Comp7OfferTokenListener__noNoftifyRewardViews", 
    "_Comp7OfferTokenListener__noNotifyViewTypes", 
    "_Comp7OfferTokenListener__onComp7ConfigChanged", 
    "_Comp7OfferTokenListener__onTokensUpdate", 
    "_Comp7OfferTokenListener__onViewStatusChanged", 
    "_Comp7OfferTokenListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__addNotifier

- Kind: method
- Signature: (self, notificationTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__getTimeToStart

- Kind: method
- Signature: (self, startDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onComp7ConfigChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onTokensUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onViewStatusChanged

- Kind: method
- Signature: (self, viewID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

### comp7.notification.listeners.Comp7OfferTokenListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

### comp7.notification.listeners.Comp7OfferTokenListener._createNotificationData

- Kind: method
- Signature: (self, priority, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

### comp7.notification.listeners.Comp7OfferTokenListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

### comp7.notification.listeners.Comp7OfferTokenListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

### comp7.notification.listeners.Comp7RewardsSelectionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7RewardsSelectionView__getSelectedMetaTabId", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDefaultTab", 
    "_getRewardType", 
    "_getTypesSortKey", 
    "_helper", 
    "_processReceivedRewards"
  ], 
  "bases": [
    "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
  ]
}

### comp7.notification.listeners.Comp7RewardsSelectionView._Comp7RewardsSelectionView__getSelectedMetaTabId

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7RewardsSelectionView"
}

### comp7.notification.listeners.Comp7RewardsSelectionView._getDefaultTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7RewardsSelectionView"
}

### comp7.notification.listeners.Comp7RewardsSelectionView._getRewardType

- Kind: method
- Signature: (self, reward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7RewardsSelectionView"
}

### comp7.notification.listeners.Comp7RewardsSelectionView._getTypesSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7RewardsSelectionView"
}

### comp7.notification.listeners.Comp7RewardsSelectionView._processReceivedRewards

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7RewardsSelectionView"
}

### comp7.notification.listeners.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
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

### comp7.notification.listeners.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IGuiLoader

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

### comp7.notification.listeners.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.MessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_make", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### comp7.notification.listeners.MessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.MessageDecorator"
}

### comp7.notification.listeners.MessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.MessageDecorator"
}

### comp7.notification.listeners.MessageDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.MessageDecorator"
}

### comp7.notification.listeners.MessageDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.MessageDecorator"
}

### comp7.notification.listeners.MessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.MessageDecorator"
}

### comp7.notification.listeners.MessageDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.MessageDecorator"
}

### comp7.notification.listeners.NOTIFICATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.notification.listeners.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.notification.listeners.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Notifiable"
}

### comp7.notification.listeners.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Notifiable"
}

### comp7.notification.listeners.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Notifiable"
}

### comp7.notification.listeners.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Notifiable"
}

### comp7.notification.listeners.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Notifiable"
}

### comp7.notification.listeners.NotificationData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

NotificationData(entityID, savedData, priorityLevel, entity)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entity", 
    "entityID", 
    "priorityLevel", 
    "savedData"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7.notification.listeners.NotificationData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.NotificationData"
}

### comp7.notification.listeners.NotificationData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new NotificationData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.NotificationData"
}

### comp7.notification.listeners.NotificationData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new NotificationData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.NotificationData"
}

### comp7.notification.listeners.NotificationData.entity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.NotificationData"
}

### comp7.notification.listeners.NotificationData.entityID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.NotificationData"
}

### comp7.notification.listeners.NotificationData.priorityLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.NotificationData"
}

### comp7.notification.listeners.NotificationData.savedData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.NotificationData"
}

### comp7.notification.listeners.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.notification.listeners.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.NotificationPriorityLevel"
}

### comp7.notification.listeners.SimpleNotifier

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

### comp7.notification.listeners.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.SimpleNotifier"
}

### comp7.notification.listeners.TokensRewardsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_TokensRewardsView__isSelectableReward", 
    "_TokensRewardsView__onOpenNextScreen", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getMainRewardsCount", 
    "_onClose", 
    "_onLoading", 
    "_packBonuses", 
    "_setProductsData", 
    "willOpenRewardsSelection"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView"
  ]
}

### comp7.notification.listeners.TokensRewardsView._TokensRewardsView__isSelectableReward

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

### comp7.notification.listeners.TokensRewardsView._TokensRewardsView__onOpenNextScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

### comp7.notification.listeners.TokensRewardsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

### comp7.notification.listeners.TokensRewardsView._getMainRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

### comp7.notification.listeners.TokensRewardsView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

### comp7.notification.listeners.TokensRewardsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

### comp7.notification.listeners.TokensRewardsView._packBonuses

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

### comp7.notification.listeners.TokensRewardsView._setProductsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

### comp7.notification.listeners.TokensRewardsView.willOpenRewardsSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

### comp7.notification.listeners.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### comp7.notification.listeners.YearlyRewardsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_YearlyRewardsView__bonuses", 
    "_YearlyRewardsView__comp7Controller", 
    "_YearlyRewardsView__hasOfferReward", 
    "_YearlyRewardsView__hasYearlyVehicle", 
    "_YearlyRewardsView__itemsCache", 
    "_YearlyRewardsView__offersDataProvider", 
    "_YearlyRewardsView__onChangeType", 
    "_YearlyRewardsView__onOffersUpdated", 
    "_YearlyRewardsView__onOpenNextScreen", 
    "_YearlyRewardsView__onVideoStateChange", 
    "_YearlyRewardsView__onWindowAccessibilityChanged", 
    "_YearlyRewardsView__updateSeasonsResults", 
    "_YearlyRewardsView__updateYearlyVehicle", 
    "_YearlyRewardsView__willOpenRewardsSelection", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getMainRewardsCount", 
    "_onClose", 
    "_onLoading", 
    "_packBonuses", 
    "createToolTip", 
    "willOpenRewardsSelection"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
  ]
}

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onChangeType

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onOffersUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onOpenNextScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onVideoStateChange

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onWindowAccessibilityChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__updateSeasonsResults

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__updateYearlyVehicle

- Kind: method
- Signature: (self, model, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

### comp7.notification.listeners.YearlyRewardsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

### comp7.notification.listeners.YearlyRewardsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

### comp7.notification.listeners.YearlyRewardsView._getMainRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

### comp7.notification.listeners.YearlyRewardsView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

### comp7.notification.listeners.YearlyRewardsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

### comp7.notification.listeners.YearlyRewardsView._packBonuses

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

### comp7.notification.listeners.YearlyRewardsView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

### comp7.notification.listeners.YearlyRewardsView.willOpenRewardsSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

### comp7.notification.listeners.g_clientUpdateManager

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

### comp7.notification.listeners.hasAvailableOfferTokens

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.notification.listeners.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._getValue (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._readSection (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._setValue (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.clearCache (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.convert (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getCounters (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getFilter (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getManualData (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setCounters (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setFilter (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setManualData (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners.BaseReminderListener — DECLARES_METHOD → comp7.notification.listeners.BaseReminderListener._cmpNotifications (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener — DECLARES_METHOD → comp7.notification.listeners.BaseReminderListener._createDecorator (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener — DECLARES_METHOD → comp7.notification.listeners.BaseReminderListener._createNotificationData (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener — DECLARES_METHOD → comp7.notification.listeners.BaseReminderListener._getNotificationId (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener — DECLARES_METHOD → comp7.notification.listeners.BaseReminderListener._getNotificationType (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener — DECLARES_METHOD → comp7.notification.listeners.BaseReminderListener._notify (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener — DECLARES_METHOD → comp7.notification.listeners.BaseReminderListener._notifyOrRemove (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener — DECLARES_METHOD → comp7.notification.listeners.BaseReminderListener._removeNotification (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__getButtonState (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__onItemsSyncCompleted (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__updateEntityButtons (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator._make (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator.clear (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator.getGroup (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator.getSavedData (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator.getType (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator.isPinned (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__addNotifier (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__getTimeToStart (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onComp7ConfigChanged (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onTokensUpdate (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onViewStatusChanged (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__tryNotify (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener._createDecorator (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener._createNotificationData (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener.start (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener.stop (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- comp7.notification.listeners.Comp7OfferTokenListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- comp7.notification.listeners.Comp7RewardsSelectionView — DECLARES_METHOD → comp7.notification.listeners.Comp7RewardsSelectionView._Comp7RewardsSelectionView__getSelectedMetaTabId (Runtime class dictionary)
- comp7.notification.listeners.Comp7RewardsSelectionView — DECLARES_METHOD → comp7.notification.listeners.Comp7RewardsSelectionView._getDefaultTab (Runtime class dictionary)
- comp7.notification.listeners.Comp7RewardsSelectionView — DECLARES_METHOD → comp7.notification.listeners.Comp7RewardsSelectionView._getRewardType (Runtime class dictionary)
- comp7.notification.listeners.Comp7RewardsSelectionView — DECLARES_METHOD → comp7.notification.listeners.Comp7RewardsSelectionView._getTypesSortKey (Runtime class dictionary)
- comp7.notification.listeners.Comp7RewardsSelectionView — DECLARES_METHOD → comp7.notification.listeners.Comp7RewardsSelectionView._processReceivedRewards (Runtime class dictionary)
- comp7.notification.listeners.Comp7RewardsSelectionView — INHERITS → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase (Runtime class __bases__)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.bans (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.isElite (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.progression (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.rating (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.subModes (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.notification.listeners.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.notification.listeners.IGuiLoader — DECLARES_METHOD → comp7.notification.listeners.IGuiLoader.fini (Runtime class dictionary)
- comp7.notification.listeners.IGuiLoader — DECLARES_METHOD → comp7.notification.listeners.IGuiLoader.init (Runtime class dictionary)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.entitiesFactory (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.formatters (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.layoutManager (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.resourceManager (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.scale (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.systemLocale (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.tutorial (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.uiLogger (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.windowsManager (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners.MessageDecorator — DECLARES_METHOD → comp7.notification.listeners.MessageDecorator._make (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator — DECLARES_METHOD → comp7.notification.listeners.MessageDecorator.getGroup (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator — DECLARES_METHOD → comp7.notification.listeners.MessageDecorator.getOrder (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator — DECLARES_METHOD → comp7.notification.listeners.MessageDecorator.getSavedData (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator — DECLARES_METHOD → comp7.notification.listeners.MessageDecorator.getType (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator — DECLARES_METHOD → comp7.notification.listeners.MessageDecorator.update (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- comp7.notification.listeners.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners.Notifiable — DECLARES_METHOD → comp7.notification.listeners.Notifiable.addNotificator (Runtime class dictionary)
- comp7.notification.listeners.Notifiable — DECLARES_METHOD → comp7.notification.listeners.Notifiable.addNotificators (Runtime class dictionary)
- comp7.notification.listeners.Notifiable — DECLARES_METHOD → comp7.notification.listeners.Notifiable.clearNotification (Runtime class dictionary)
- comp7.notification.listeners.Notifiable — DECLARES_METHOD → comp7.notification.listeners.Notifiable.startNotification (Runtime class dictionary)
- comp7.notification.listeners.Notifiable — DECLARES_METHOD → comp7.notification.listeners.Notifiable.stopNotification (Runtime class dictionary)
- comp7.notification.listeners.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners.NotificationData — DECLARES_METHOD → comp7.notification.listeners.NotificationData._asdict (Runtime class dictionary)
- comp7.notification.listeners.NotificationData — DECLARES_METHOD → comp7.notification.listeners.NotificationData._make (Runtime class dictionary)
- comp7.notification.listeners.NotificationData — DECLARES_METHOD → comp7.notification.listeners.NotificationData._replace (Runtime class dictionary)
- comp7.notification.listeners.NotificationData — DECLARES_PROPERTY → comp7.notification.listeners.NotificationData.entity (Runtime property descriptor)
- comp7.notification.listeners.NotificationData — DECLARES_PROPERTY → comp7.notification.listeners.NotificationData.entityID (Runtime property descriptor)
- comp7.notification.listeners.NotificationData — DECLARES_PROPERTY → comp7.notification.listeners.NotificationData.priorityLevel (Runtime property descriptor)
- comp7.notification.listeners.NotificationData — DECLARES_PROPERTY → comp7.notification.listeners.NotificationData.savedData (Runtime property descriptor)
- comp7.notification.listeners.NotificationData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.notification.listeners.NotificationPriorityLevel — DECLARES_METHOD → comp7.notification.listeners.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- comp7.notification.listeners.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners.SimpleNotifier — DECLARES_METHOD → comp7.notification.listeners.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- comp7.notification.listeners.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView._TokensRewardsView__isSelectableReward (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView._TokensRewardsView__onOpenNextScreen (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView._getEvents (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView._getMainRewardsCount (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView._onClose (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView._onLoading (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView._packBonuses (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView._setProductsData (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView.willOpenRewardsSelection (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — INHERITS → comp7.gui.impl.lobby.rewards_screen._QuestRewardsView (Runtime class __bases__)
- comp7.notification.listeners.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onChangeType (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onOffersUpdated (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onOpenNextScreen (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onVideoStateChange (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onWindowAccessibilityChanged (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__updateSeasonsResults (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__updateYearlyVehicle (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._finalize (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._getEvents (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._getMainRewardsCount (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._onClose (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._onLoading (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._packBonuses (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView.createToolTip (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView.willOpenRewardsSelection (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — INHERITS → comp7.gui.impl.lobby.rewards_screen._BaseRewardsView (Runtime class __bases__)
- comp7.notification.listeners.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- comp7.notification.listeners — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7.notification.listeners — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.notification.listeners — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:18Z | runtime_introspection | Read-only REPL inventory: 226 symbols and 225 relationships.
