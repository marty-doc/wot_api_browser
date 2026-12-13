# open_bundle.skeletons runtime API

- Module: open_bundle.skeletons
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:07Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### open_bundle.skeletons

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "IOpenBundleController", 
    "OpenBundleController", 
    "absolute_import", 
    "open_bundle_controller", 
    "registerGameControllers", 
    "registerOpenBundleController"
  ]
}

### open_bundle.skeletons.IOpenBundleController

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

### open_bundle.skeletons.IOpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

### open_bundle.skeletons.IOpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

### open_bundle.skeletons.IOpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

### open_bundle.skeletons.IOpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

### open_bundle.skeletons.IOpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

### open_bundle.skeletons.IOpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

### open_bundle.skeletons.IOpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

### open_bundle.skeletons.IOpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

### open_bundle.skeletons.IOpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

### open_bundle.skeletons.IOpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

### open_bundle.skeletons.IOpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

### open_bundle.skeletons.IOpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

### open_bundle.skeletons.IOpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

### open_bundle.skeletons.IOpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

### open_bundle.skeletons.IOpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

### open_bundle.skeletons.OpenBundleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_OpenBundleController__clear", 
    "_OpenBundleController__createConfig", 
    "_OpenBundleController__getTimeToStatusChange", 
    "_OpenBundleController__lobbyContext", 
    "_OpenBundleController__onClientUpdated", 
    "_OpenBundleController__onServerSettingsChanged", 
    "_OpenBundleController__startNotifiers", 
    "_OpenBundleController__stop", 
    "_getEvents", 
    "bundleIDs", 
    "config", 
    "fini", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "init", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "selectRandomBattle"
  ], 
  "bases": [
    "open_bundle.skeletons.open_bundle_controller.IOpenBundleController", 
    "helpers.events_handler.EventsHandler"
  ]
}

### open_bundle.skeletons.OpenBundleController._OpenBundleController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController._OpenBundleController__createConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController._OpenBundleController__getTimeToStatusChange

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController._OpenBundleController__onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController._OpenBundleController__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController._OpenBundleController__startNotifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController._OpenBundleController__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.onLobbyInited

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.registerGameControllers

- Kind: function
- Signature: (controllersList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.skeletons.registerOpenBundleController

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

- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_PROPERTY → open_bundle.skeletons.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.skeletons.IOpenBundleController — DECLARES_PROPERTY → open_bundle.skeletons.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.skeletons.IOpenBundleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController._OpenBundleController__clear (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController._OpenBundleController__createConfig (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController._OpenBundleController__getTimeToStatusChange (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController._OpenBundleController__onClientUpdated (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController._OpenBundleController__onServerSettingsChanged (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController._OpenBundleController__startNotifiers (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController._OpenBundleController__stop (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController._getEvents (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.fini (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.init (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.onAvatarBecomePlayer (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.onDisconnected (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.onLobbyInited (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_PROPERTY → open_bundle.skeletons.OpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.skeletons.OpenBundleController — DECLARES_PROPERTY → open_bundle.skeletons.OpenBundleController.config (Runtime property descriptor)
- open_bundle.skeletons.OpenBundleController — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- open_bundle.skeletons.OpenBundleController — INHERITS → open_bundle.skeletons.open_bundle_controller.IOpenBundleController (Runtime class __bases__)
- open_bundle.skeletons — IMPORTS → open_bundle.skeletons.open_bundle_controller (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:07Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 47 relationships.
