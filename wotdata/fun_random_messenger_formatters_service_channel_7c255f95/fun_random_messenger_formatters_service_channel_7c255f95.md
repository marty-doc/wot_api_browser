# fun_random.messenger.formatters.service_channel runtime API

- Module: fun_random.messenger.formatters.service_channel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:33Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### fun_random.messenger.formatters.service_channel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "FunAssetPacksMixin", 
    "FunNotificationType", 
    "FunProgressionWatcher", 
    "FunRandomNewSubModesMessageDecorator", 
    "FunRandomNotificationsFormatter", 
    "FunSubModesWatcher", 
    "ILimitedUIController", 
    "LUI_RULES", 
    "MessageData", 
    "NotificationPriorityLevel", 
    "R", 
    "ServiceChannelFormatter", 
    "_INFO_HEADER_TEMPLATE", 
    "_NEW_SUB_MODES_TEMPLATE", 
    "_WARNING_HEADER_TEMPLATE", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_settings", 
    "hasActiveProgression", 
    "hasSpecifiedSubModes", 
    "logging", 
    "typing"
  ]
}

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeAssetsConfiguration

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunAssetPacksMixin"
}

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeAssetsPointer

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunAssetPacksMixin"
}

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeDetailedUserName

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunAssetPacksMixin"
}

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeIconsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunAssetPacksMixin"
}

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeLocalsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunAssetPacksMixin"
}

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeNameKwargs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunAssetPacksMixin"
}

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeUserName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunAssetPacksMixin"
}

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getPrebattleConditionIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunAssetPacksMixin"
}

### fun_random.messenger.formatters.service_channel.FunNotificationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "NEW_PROGRESSION", 
    "NEW_SUB_MODES", 
    "STOP_ALL_SUB_MODES", 
    "STOP_SUB_MODES", 
    "SWITCH_OFF_SUB_MODES", 
    "SWITCH_ON_SUB_MODES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.messenger.formatters.service_channel.FunProgressionWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.messenger.formatters.service_channel.FunProgressionWatcher.getActiveProgression

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunProgressionWatcher"
}

### fun_random.messenger.formatters.service_channel.FunProgressionWatcher.showActiveProgressionPage

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunProgressionWatcher"
}

### fun_random.messenger.formatters.service_channel.FunProgressionWatcher.startProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunProgressionWatcher"
}

### fun_random.messenger.formatters.service_channel.FunProgressionWatcher.stopProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunProgressionWatcher"
}

### fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_FunRandomNewSubModesMessageDecorator__updateButtons", 
    "_FunRandomNewSubModesMessageDecorator__updateSubModes", 
    "_HIDDEN_STATES", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator._FunRandomNewSubModesMessageDecorator__updateButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator"
}

### fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator._FunRandomNewSubModesMessageDecorator__updateSubModes

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator"
}

### fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator"
}

### fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator"
}

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_FunRandomNotificationsFormatter__DECORATOR", 
    "_FunRandomNotificationsFormatter__LIMITED_UI", 
    "_FunRandomNotificationsFormatter__PRIORITY", 
    "_FunRandomNotificationsFormatter__TEMPLATE", 
    "_FunRandomNotificationsFormatter__addProgressionPath", 
    "_FunRandomNotificationsFormatter__limitedUIController", 
    "_formatNewProgression", 
    "_formatNewSubModes", 
    "_formatStopAllSubModes", 
    "_formatStopSubModes", 
    "_formatSwitchOffSubModes", 
    "_formatSwitchOnSubModes", 
    "_getMessageText", 
    "_getSubModesText", 
    "canBeEmpty", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._FunRandomNotificationsFormatter__addProgressionPath

- Kind: method
- Signature: (self, textRes, isNewProgression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatNewProgression

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatNewSubModes

- Kind: method
- Signature: (subModesWatcher, subModesIDs, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatStopAllSubModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatStopSubModes

- Kind: method
- Signature: (subModesWatcher, subModesIDs, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatSwitchOffSubModes

- Kind: method
- Signature: (subModesWatcher, subModesIDs, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatSwitchOnSubModes

- Kind: method
- Signature: (subModesWatcher, subModesIDs, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._getMessageText

- Kind: method
- Signature: (self, notificationType, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._getSubModesText

- Kind: method
- Signature: (cls, subModesIDs, multipleTextRes, singleTextRes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter.format

- Kind: method
- Signature: (self, message, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

### fun_random.messenger.formatters.service_channel.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### fun_random.messenger.formatters.service_channel.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

### fun_random.messenger.formatters.service_channel.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

### fun_random.messenger.formatters.service_channel.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

### fun_random.messenger.formatters.service_channel.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

### fun_random.messenger.formatters.service_channel.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

### fun_random.messenger.formatters.service_channel.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

### fun_random.messenger.formatters.service_channel.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

### fun_random.messenger.formatters.service_channel.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

### fun_random.messenger.formatters.service_channel.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

### fun_random.messenger.formatters.service_channel.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

### fun_random.messenger.formatters.service_channel.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

### fun_random.messenger.formatters.service_channel.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

### fun_random.messenger.formatters.service_channel.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

### fun_random.messenger.formatters.service_channel.MessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MessageData(data, settings)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### fun_random.messenger.formatters.service_channel.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.MessageData"
}

### fun_random.messenger.formatters.service_channel.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.MessageData"
}

### fun_random.messenger.formatters.service_channel.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.MessageData"
}

### fun_random.messenger.formatters.service_channel.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.service_channel.MessageData"
}

### fun_random.messenger.formatters.service_channel.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.service_channel.MessageData"
}

### fun_random.messenger.formatters.service_channel.NotificationPriorityLevel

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

### fun_random.messenger.formatters.service_channel.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.NotificationPriorityLevel"
}

### fun_random.messenger.formatters.service_channel.ServiceChannelFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### fun_random.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### fun_random.messenger.formatters.service_channel.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### fun_random.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### fun_random.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### fun_random.messenger.formatters.service_channel._INFO_HEADER_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.messenger.formatters.service_channel._NEW_SUB_MODES_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.messenger.formatters.service_channel._WARNING_HEADER_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.messenger.formatters.service_channel._logger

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

### fun_random.messenger.formatters.service_channel.hasActiveProgression

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.messenger.formatters.service_channel.hasSpecifiedSubModes

- Kind: function
- Signature: (defReturn=, abortAction=)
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

- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunNotificationType — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunProgressionWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunProgressionWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunProgressionWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunProgressionWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunProgressionWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator._FunRandomNewSubModesMessageDecorator__updateButtons (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator._FunRandomNewSubModesMessageDecorator__updateSubModes (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator._make (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator.clear (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._FunRandomNotificationsFormatter__addProgressionPath (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatNewProgression (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatNewSubModes (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatStopAllSubModes (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatStopSubModes (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatSwitchOffSubModes (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatSwitchOnSubModes (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._getMessageText (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._getSubModesText (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter.canBeEmpty (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter.format (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.ILimitedUIController — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.ILimitedUIController.completeAllRules (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ILimitedUIController — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ILimitedUIController — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.ILimitedUIController.completeRule (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ILimitedUIController — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ILimitedUIController — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.ILimitedUIController.startObserve (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ILimitedUIController — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.ILimitedUIController.startObserves (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ILimitedUIController — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.ILimitedUIController.stopObserve (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ILimitedUIController — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.ILimitedUIController.stopObserves (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ILimitedUIController — DECLARES_PROPERTY → fun_random.messenger.formatters.service_channel.ILimitedUIController.configVersion (Runtime property descriptor)
- fun_random.messenger.formatters.service_channel.ILimitedUIController — DECLARES_PROPERTY → fun_random.messenger.formatters.service_channel.ILimitedUIController.isEnabled (Runtime property descriptor)
- fun_random.messenger.formatters.service_channel.ILimitedUIController — DECLARES_PROPERTY → fun_random.messenger.formatters.service_channel.ILimitedUIController.isInited (Runtime property descriptor)
- fun_random.messenger.formatters.service_channel.ILimitedUIController — DECLARES_PROPERTY → fun_random.messenger.formatters.service_channel.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- fun_random.messenger.formatters.service_channel.ILimitedUIController — DECLARES_PROPERTY → fun_random.messenger.formatters.service_channel.ILimitedUIController.version (Runtime property descriptor)
- fun_random.messenger.formatters.service_channel.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → fun_random.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)
- fun_random.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → fun_random.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- fun_random.messenger.formatters.service_channel.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.NotificationPriorityLevel — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.ServiceChannelFormatter.format (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → fun_random.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ServiceChannelFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- fun_random.messenger.formatters.service_channel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- fun_random.messenger.formatters.service_channel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.messenger.formatters.service_channel — IMPORTS → logging (Runtime module namespace reference)
- fun_random.messenger.formatters.service_channel — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:33Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 85 relationships.
