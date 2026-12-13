# gui.impl.lobby.account_completion.utils.decorators runtime API

- Module: gui.impl.lobby.account_completion.utils.decorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:53:09Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.impl.lobby.account_completion.utils.decorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "IOverlayController", 
    "_WAITING_DELAY", 
    "delay", 
    "dependency", 
    "waitShowOverlay", 
    "wg_async", 
    "wg_await", 
    "wraps"
  ]
}

### gui.impl.lobby.account_completion.utils.decorators.IOverlayController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isActive", 
    "onStateChanged", 
    "setOverlayState", 
    "waitShow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.account_completion.utils.decorators.IOverlayController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_completion.utils.decorators.IOverlayController"
}

### gui.impl.lobby.account_completion.utils.decorators.IOverlayController.setOverlayState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_completion.utils.decorators.IOverlayController"
}

### gui.impl.lobby.account_completion.utils.decorators.IOverlayController.waitShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_completion.utils.decorators.IOverlayController"
}

### gui.impl.lobby.account_completion.utils.decorators._WAITING_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.lobby.account_completion.utils.decorators.delay

- Kind: function
- Signature: (timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.account_completion.utils.decorators.waitShowOverlay

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.account_completion.utils.decorators.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.account_completion.utils.decorators.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.account_completion.utils.decorators.wraps

- Kind: function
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

- gui.impl.lobby.account_completion.utils.decorators.IOverlayController — DECLARES_METHOD → gui.impl.lobby.account_completion.utils.decorators.IOverlayController.setOverlayState (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.decorators.IOverlayController — DECLARES_METHOD → gui.impl.lobby.account_completion.utils.decorators.IOverlayController.waitShow (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.decorators.IOverlayController — DECLARES_PROPERTY → gui.impl.lobby.account_completion.utils.decorators.IOverlayController.isActive (Runtime property descriptor)
- gui.impl.lobby.account_completion.utils.decorators.IOverlayController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_completion.utils.decorators — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:53:09Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 5 relationships.
