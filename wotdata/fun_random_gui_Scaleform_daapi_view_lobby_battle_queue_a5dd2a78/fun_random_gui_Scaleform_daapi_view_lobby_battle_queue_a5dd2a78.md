# fun_random.gui.Scaleform.daapi.view.lobby.battle_queue runtime API

- Module: fun_random.gui.Scaleform.daapi.view.lobby.battle_queue
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:12Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "FunAssetPacksMixin", 
    "FunRandomQueueProvider", 
    "FunSubModesWatcher", 
    "RandomQueueProvider", 
    "absolute_import", 
    "backport", 
    "hasDesiredSubMode"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin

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

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin.getModeAssetsConfiguration

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin.getModeAssetsPointer

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin.getModeDetailedUserName

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin.getModeIconsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin.getModeLocalsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin.getModeNameKwargs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin.getModeUserName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin.getPrebattleConditionIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_FunRandomQueueProvider__getTitle", 
    "_doRequestQueueInfo", 
    "_getRequestQueueInfoParams", 
    "getIconPath", 
    "getTitle", 
    "needAdditionalInfo", 
    "processQueueInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.RandomQueueProvider", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider._FunRandomQueueProvider__getTitle

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider._doRequestQueueInfo

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider._getRequestQueueInfoParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider.getIconPath

- Kind: method
- Signature: (self, iconlabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider.getTitle

- Kind: method
- Signature: (self, guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider.needAdditionalInfo

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider.processQueueInfo

- Kind: method
- Signature: (self, qInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher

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

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_createCommonPlayerString", 
    "_isStartButtonDisplayed", 
    "additionalInfo", 
    "needAdditionalInfo", 
    "processQueueInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.QueueProvider"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider._createCommonPlayerString

- Kind: method
- Signature: (self, playerCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider._isStartButtonDisplayed

- Kind: method
- Signature: (vClasses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.additionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.needAdditionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.processQueueInfo

- Kind: method
- Signature: (self, qInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.hasDesiredSubMode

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

- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunAssetPacksMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider._FunRandomQueueProvider__getTitle (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider._doRequestQueueInfo (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider._getRequestQueueInfoParams (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider.getIconPath (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider.getTitle (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider.needAdditionalInfo (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider.processQueueInfo (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunRandomQueueProvider — INHERITS → gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.RandomQueueProvider (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider._createCommonPlayerString (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider._isStartButtonDisplayed (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.additionalInfo (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.needAdditionalInfo (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.processQueueInfo (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider — INHERITS → gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.QueueProvider (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.battle_queue — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:30Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 42 relationships.
