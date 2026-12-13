# fun_random.gui.feature.util.fun_mixins runtime API

- Module: fun_random.gui.feature.util.fun_mixins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:56Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.util.fun_mixins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "FunAssetPacksMixin", 
    "FunEventScope", 
    "FunEventType", 
    "FunProgressionWatcher", 
    "FunSubModeAccountSettings", 
    "FunSubModeHolder", 
    "FunSubModesWatcher", 
    "IFunRandomController", 
    "SELECTOR_BATTLE_TYPES", 
    "UNKNOWN_EVENT_ID", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "first", 
    "hasActiveProgression", 
    "hasAnySubMode", 
    "hasSingleSubMode", 
    "hasSpecifiedSubMode", 
    "logging", 
    "notifyCaller", 
    "selectorUtils", 
    "showFunRandomInfoPage", 
    "showFunRandomModeSubSelectorWindow", 
    "showFunRandomProgressionWindow", 
    "typing"
  ]
}

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin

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

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeAssetsConfiguration

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
}

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeAssetsPointer

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
}

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeDetailedUserName

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
}

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeIconsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
}

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeLocalsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
}

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeNameKwargs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
}

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeUserName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
}

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getPrebattleConditionIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
}

### fun_random.gui.feature.util.fun_mixins.FunEventScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "DEFAULT", 
    "DESIRABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### fun_random.gui.feature.util.fun_mixins.FunEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "PROGRESSION_TICK", 
    "PROGRESSION_UPDATE", 
    "SUB_SELECTION", 
    "SUB_SETTINGS", 
    "SUB_STATUS_TICK", 
    "SUB_STATUS_UPDATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher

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

### fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher.getActiveProgression

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher.showActiveProgressionPage

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher.startProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher.stopProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getSettings", 
    "isInfoPageShown", 
    "setInfoPageShown", 
    "setSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings.getSettings

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings.isInfoPageShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings.setInfoPageShown

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings.setSettings

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModeHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "catchSubMode", 
    "getHoldingSubMode", 
    "releaseSubMode"
  ], 
  "bases": [
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.feature.util.fun_mixins.FunSubModeHolder.catchSubMode

- Kind: method
- Signature: (self, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModeHolder"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModeHolder.getHoldingSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModeHolder"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModeHolder.releaseSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModeHolder"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher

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

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

### fun_random.gui.feature.util.fun_mixins.IFunRandomController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.hiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.notifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.progressions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.selectFunRandomBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.subModesHolder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.subModesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.subscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

### fun_random.gui.feature.util.fun_mixins.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.feature.util.fun_mixins.UNKNOWN_EVENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### fun_random.gui.feature.util.fun_mixins._logger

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

### fun_random.gui.feature.util.fun_mixins.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_mixins.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_mixins.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_mixins.hasActiveProgression

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_mixins.hasAnySubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_mixins.hasSingleSubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_mixins.hasSpecifiedSubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_mixins.notifyCaller

- Kind: function
- Signature: (callback, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_mixins.showFunRandomInfoPage

- Kind: function
- Signature: (infoPageUrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_mixins.showFunRandomModeSubSelectorWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_mixins.showFunRandomProgressionWindow

- Kind: function
- Signature: ()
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

- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.FunEventScope — INHERITS → enum.IntEnum (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.FunEventType — INHERITS → enum.IntEnum (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings.isInfoPageShown (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings.setInfoPageShown (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.FunSubModeHolder — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModeHolder.catchSubMode (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModeHolder — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModeHolder.getHoldingSubMode (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModeHolder — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModeHolder.releaseSubMode (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModeHolder — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_mixins.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_mixins.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_mixins.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_mixins.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_mixins.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_mixins.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_mixins.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- fun_random.gui.feature.util.fun_mixins — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.feature.util.fun_mixins — IMPORTS → gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- fun_random.gui.feature.util.fun_mixins — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.gui.feature.util.fun_mixins — IMPORTS → logging (Runtime module namespace reference)
- fun_random.gui.feature.util.fun_mixins — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:09Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 63 relationships.
