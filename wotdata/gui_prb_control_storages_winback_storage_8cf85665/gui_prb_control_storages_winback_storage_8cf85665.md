# gui.prb_control.storages.winback_storage runtime API

- Module: gui.prb_control.storages.winback_storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:06Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### gui.prb_control.storages.winback_storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IWinbackController", 
    "SessionStorage", 
    "WinbackStorage", 
    "dependency"
  ]
}

### gui.prb_control.storages.winback_storage.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.prb_control.storages.winback_storage.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

### gui.prb_control.storages.winback_storage.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

### gui.prb_control.storages.winback_storage.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

### gui.prb_control.storages.winback_storage.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

### gui.prb_control.storages.winback_storage.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

### gui.prb_control.storages.winback_storage.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

### gui.prb_control.storages.winback_storage.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

### gui.prb_control.storages.winback_storage.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

### gui.prb_control.storages.winback_storage.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

### gui.prb_control.storages.winback_storage.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

### gui.prb_control.storages.winback_storage.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

### gui.prb_control.storages.winback_storage.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

### gui.prb_control.storages.winback_storage.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

### gui.prb_control.storages.winback_storage.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

### gui.prb_control.storages.winback_storage.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

### gui.prb_control.storages.winback_storage.SessionStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_GUI_TYPE", 
    "_determineSelection", 
    "_isSelected", 
    "clear", 
    "isModeSelected", 
    "onAvatarBecomePlayer", 
    "release", 
    "suspend"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

### gui.prb_control.storages.winback_storage.SessionStorage._determineSelection

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.SessionStorage"
}

### gui.prb_control.storages.winback_storage.SessionStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.SessionStorage"
}

### gui.prb_control.storages.winback_storage.SessionStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.SessionStorage"
}

### gui.prb_control.storages.winback_storage.SessionStorage.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.SessionStorage"
}

### gui.prb_control.storages.winback_storage.SessionStorage.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.SessionStorage"
}

### gui.prb_control.storages.winback_storage.SessionStorage.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.SessionStorage"
}

### gui.prb_control.storages.winback_storage.WinbackStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_WinbackStorage__winbackController", 
    "_determineSelection", 
    "isModeAvailable", 
    "isModeSelected"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

### gui.prb_control.storages.winback_storage.WinbackStorage._determineSelection

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.WinbackStorage"
}

### gui.prb_control.storages.winback_storage.WinbackStorage.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.WinbackStorage"
}

### gui.prb_control.storages.winback_storage.WinbackStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.winback_storage.WinbackStorage"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.storages.winback_storage.IWinbackController — DECLARES_METHOD → gui.prb_control.storages.winback_storage.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController — DECLARES_METHOD → gui.prb_control.storages.winback_storage.IWinbackController.getQuestType (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController — DECLARES_METHOD → gui.prb_control.storages.winback_storage.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController — DECLARES_METHOD → gui.prb_control.storages.winback_storage.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController — DECLARES_METHOD → gui.prb_control.storages.winback_storage.IWinbackController.isEnabled (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController — DECLARES_METHOD → gui.prb_control.storages.winback_storage.IWinbackController.isFinished (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController — DECLARES_METHOD → gui.prb_control.storages.winback_storage.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController — DECLARES_METHOD → gui.prb_control.storages.winback_storage.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController — DECLARES_METHOD → gui.prb_control.storages.winback_storage.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController — DECLARES_METHOD → gui.prb_control.storages.winback_storage.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController — DECLARES_METHOD → gui.prb_control.storages.winback_storage.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController — DECLARES_METHOD → gui.prb_control.storages.winback_storage.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController — DECLARES_PROPERTY → gui.prb_control.storages.winback_storage.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.prb_control.storages.winback_storage.IWinbackController — DECLARES_PROPERTY → gui.prb_control.storages.winback_storage.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.prb_control.storages.winback_storage.IWinbackController — DECLARES_PROPERTY → gui.prb_control.storages.winback_storage.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.prb_control.storages.winback_storage.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.storages.winback_storage.SessionStorage — DECLARES_METHOD → gui.prb_control.storages.winback_storage.SessionStorage._determineSelection (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.SessionStorage — DECLARES_METHOD → gui.prb_control.storages.winback_storage.SessionStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.SessionStorage — DECLARES_METHOD → gui.prb_control.storages.winback_storage.SessionStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.SessionStorage — DECLARES_METHOD → gui.prb_control.storages.winback_storage.SessionStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.SessionStorage — DECLARES_METHOD → gui.prb_control.storages.winback_storage.SessionStorage.release (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.SessionStorage — DECLARES_METHOD → gui.prb_control.storages.winback_storage.SessionStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.SessionStorage — INHERITS → gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.winback_storage.WinbackStorage — DECLARES_METHOD → gui.prb_control.storages.winback_storage.WinbackStorage._determineSelection (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.WinbackStorage — DECLARES_METHOD → gui.prb_control.storages.winback_storage.WinbackStorage.isModeAvailable (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.WinbackStorage — DECLARES_METHOD → gui.prb_control.storages.winback_storage.WinbackStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.WinbackStorage — INHERITS → gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- gui.prb_control.storages.winback_storage — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:06Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 28 relationships.
