# fun_random.gui.battle_control.arena_info.arena_descrs runtime API

- Module: fun_random.gui.battle_control.arena_info.arena_descrs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:02Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### fun_random.gui.battle_control.arena_info.arena_descrs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ArenaDescriptionWithInvitation", 
    "FunAssetPacksMixin", 
    "FunRandomArenaDescription", 
    "FunSubModesWatcher", 
    "absolute_import", 
    "backport", 
    "hasBattleSubMode"
  ]
}

### fun_random.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isInvitationEnabled"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription"
  ]
}

### fun_random.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation.isInvitationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin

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

### fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin.getModeAssetsConfiguration

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin.getModeAssetsPointer

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin.getModeDetailedUserName

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin.getModeIconsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin.getModeLocalsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin.getModeNameKwargs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin.getModeUserName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin.getPrebattleConditionIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunRandomArenaDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_FunRandomArenaDescription__getDescriptionString", 
    "getBattleTypeIconPath", 
    "getDescriptionString"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunRandomArenaDescription._FunRandomArenaDescription__getDescriptionString

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunRandomArenaDescription"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunRandomArenaDescription.getBattleTypeIconPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunRandomArenaDescription"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunRandomArenaDescription.getDescriptionString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunRandomArenaDescription"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher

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

### fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher"
}

### fun_random.gui.battle_control.arena_info.arena_descrs.hasBattleSubMode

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

- fun_random.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation.isInvitationEnabled (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation — INHERITS → gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription (Runtime class __bases__)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunAssetPacksMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunRandomArenaDescription — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunRandomArenaDescription._FunRandomArenaDescription__getDescriptionString (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunRandomArenaDescription — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunRandomArenaDescription.getBattleTypeIconPath (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunRandomArenaDescription — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunRandomArenaDescription.getDescriptionString (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunRandomArenaDescription — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunRandomArenaDescription — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunRandomArenaDescription — INHERITS → gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation (Runtime class __bases__)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.battle_control.arena_info.arena_descrs.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_control.arena_info.arena_descrs — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:02Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 34 relationships.
