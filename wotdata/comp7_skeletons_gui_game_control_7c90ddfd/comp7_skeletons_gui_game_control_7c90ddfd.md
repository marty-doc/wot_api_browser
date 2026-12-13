# comp7.skeletons.gui.game_control runtime API

- Module: comp7.skeletons.gui.game_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:18Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### comp7.skeletons.gui.game_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "IComp7ShopController", 
    "IComp7WeeklyQuestsController", 
    "IGameController", 
    "absolute_import", 
    "typing"
  ]
}

### comp7.skeletons.gui.game_control.IComp7ShopController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "buyProduct", 
    "getProducts", 
    "hasNewDiscounts", 
    "hasNewProducts", 
    "isShopEnabled", 
    "onDataUpdated", 
    "onShopStateChanged", 
    "validateCachedProducts"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.skeletons.gui.game_control.IComp7ShopController.buyProduct

- Kind: method
- Signature: (self, productCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.skeletons.gui.game_control.IComp7ShopController"
}

### comp7.skeletons.gui.game_control.IComp7ShopController.getProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.skeletons.gui.game_control.IComp7ShopController"
}

### comp7.skeletons.gui.game_control.IComp7ShopController.hasNewDiscounts

- Kind: method
- Signature: (self, newRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.skeletons.gui.game_control.IComp7ShopController"
}

### comp7.skeletons.gui.game_control.IComp7ShopController.hasNewProducts

- Kind: method
- Signature: (self, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.skeletons.gui.game_control.IComp7ShopController"
}

### comp7.skeletons.gui.game_control.IComp7ShopController.isShopEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.skeletons.gui.game_control.IComp7ShopController"
}

### comp7.skeletons.gui.game_control.IComp7ShopController.validateCachedProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.skeletons.gui.game_control.IComp7ShopController"
}

### comp7.skeletons.gui.game_control.IComp7WeeklyQuestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getQuests", 
    "onWeeklyQuestsUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.skeletons.gui.game_control.IComp7WeeklyQuestsController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.skeletons.gui.game_control.IComp7WeeklyQuestsController"
}

### comp7.skeletons.gui.game_control.IGameController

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

### comp7.skeletons.gui.game_control.IGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

### comp7.skeletons.gui.game_control.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

### comp7.skeletons.gui.game_control.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

### comp7.skeletons.gui.game_control.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

### comp7.skeletons.gui.game_control.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

### comp7.skeletons.gui.game_control.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

### comp7.skeletons.gui.game_control.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

### comp7.skeletons.gui.game_control.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

### comp7.skeletons.gui.game_control.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

### comp7.skeletons.gui.game_control.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

### comp7.skeletons.gui.game_control.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.skeletons.gui.game_control.IComp7ShopController — DECLARES_METHOD → comp7.skeletons.gui.game_control.IComp7ShopController.buyProduct (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IComp7ShopController — DECLARES_METHOD → comp7.skeletons.gui.game_control.IComp7ShopController.getProducts (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IComp7ShopController — DECLARES_METHOD → comp7.skeletons.gui.game_control.IComp7ShopController.hasNewDiscounts (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IComp7ShopController — DECLARES_METHOD → comp7.skeletons.gui.game_control.IComp7ShopController.hasNewProducts (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IComp7ShopController — DECLARES_METHOD → comp7.skeletons.gui.game_control.IComp7ShopController.validateCachedProducts (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IComp7ShopController — DECLARES_PROPERTY → comp7.skeletons.gui.game_control.IComp7ShopController.isShopEnabled (Runtime property descriptor)
- comp7.skeletons.gui.game_control.IComp7ShopController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.skeletons.gui.game_control.IComp7WeeklyQuestsController — DECLARES_METHOD → comp7.skeletons.gui.game_control.IComp7WeeklyQuestsController.getQuests (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IComp7WeeklyQuestsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.skeletons.gui.game_control.IGameController — DECLARES_METHOD → comp7.skeletons.gui.game_control.IGameController.fini (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController — DECLARES_METHOD → comp7.skeletons.gui.game_control.IGameController.init (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController — DECLARES_METHOD → comp7.skeletons.gui.game_control.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController — DECLARES_METHOD → comp7.skeletons.gui.game_control.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController — DECLARES_METHOD → comp7.skeletons.gui.game_control.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController — DECLARES_METHOD → comp7.skeletons.gui.game_control.IGameController.onConnected (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController — DECLARES_METHOD → comp7.skeletons.gui.game_control.IGameController.onDisconnected (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController — DECLARES_METHOD → comp7.skeletons.gui.game_control.IGameController.onLobbyInited (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController — DECLARES_METHOD → comp7.skeletons.gui.game_control.IGameController.onLobbyStarted (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController — DECLARES_METHOD → comp7.skeletons.gui.game_control.IGameController.onServerReplayEntering (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController — DECLARES_METHOD → comp7.skeletons.gui.game_control.IGameController.onServerReplayExiting (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.skeletons.gui.game_control — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:18Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 22 relationships.
