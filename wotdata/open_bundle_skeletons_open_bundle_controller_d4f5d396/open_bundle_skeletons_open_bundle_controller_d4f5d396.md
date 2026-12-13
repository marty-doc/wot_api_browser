# open_bundle.skeletons.open_bundle_controller runtime API

- Module: open_bundle.skeletons.open_bundle_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:07Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### open_bundle.skeletons.open_bundle_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IGameController", 
    "IOpenBundleController", 
    "absolute_import", 
    "typing"
  ]
}

### open_bundle.skeletons.open_bundle_controller.IGameController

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

### open_bundle.skeletons.open_bundle_controller.IGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

### open_bundle.skeletons.open_bundle_controller.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

### open_bundle.skeletons.open_bundle_controller.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

### open_bundle.skeletons.open_bundle_controller.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

### open_bundle.skeletons.open_bundle_controller.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

### open_bundle.skeletons.open_bundle_controller.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

### open_bundle.skeletons.open_bundle_controller.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

### open_bundle.skeletons.open_bundle_controller.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

### open_bundle.skeletons.open_bundle_controller.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

### open_bundle.skeletons.open_bundle_controller.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

### open_bundle.skeletons.open_bundle_controller.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- open_bundle.skeletons.open_bundle_controller.IGameController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IGameController.fini (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IGameController.init (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IGameController.onConnected (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IGameController.onDisconnected (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IGameController.onLobbyInited (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.open_bundle_controller.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController — DECLARES_PROPERTY → open_bundle.skeletons.open_bundle_controller.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController — DECLARES_PROPERTY → open_bundle.skeletons.open_bundle_controller.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.skeletons.open_bundle_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:07Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 29 relationships.
