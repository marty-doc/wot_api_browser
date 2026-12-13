# gui.shared.view_helpers.CooldownHelper runtime API

- Module: gui.shared.view_helpers.CooldownHelper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:50Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.shared.view_helpers.CooldownHelper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "CooldownHelper", 
    "EVENT_BUS_SCOPE", 
    "absolute_import", 
    "g_eventBus", 
    "getRequestCoolDown", 
    "operator", 
    "viewitems"
  ]
}

### gui.shared.view_helpers.CooldownHelper.CooldownHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_cancelCallback", 
    "_checkCooldowns", 
    "_handleSetCoolDown", 
    "_loadCallback", 
    "_onCooldownTimeLeft", 
    "isInCooldown", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.CooldownHelper.CooldownHelper._cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.CooldownHelper.CooldownHelper"
}

### gui.shared.view_helpers.CooldownHelper.CooldownHelper._checkCooldowns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.CooldownHelper.CooldownHelper"
}

### gui.shared.view_helpers.CooldownHelper.CooldownHelper._handleSetCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.CooldownHelper.CooldownHelper"
}

### gui.shared.view_helpers.CooldownHelper.CooldownHelper._loadCallback

- Kind: method
- Signature: (self, cooldown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.CooldownHelper.CooldownHelper"
}

### gui.shared.view_helpers.CooldownHelper.CooldownHelper._onCooldownTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.CooldownHelper.CooldownHelper"
}

### gui.shared.view_helpers.CooldownHelper.CooldownHelper.isInCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.CooldownHelper.CooldownHelper"
}

### gui.shared.view_helpers.CooldownHelper.CooldownHelper.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.CooldownHelper.CooldownHelper"
}

### gui.shared.view_helpers.CooldownHelper.CooldownHelper.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.CooldownHelper.CooldownHelper"
}

### gui.shared.view_helpers.CooldownHelper.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.CooldownHelper.getRequestCoolDown

- Kind: function
- Signature: (scopeID, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.view_helpers.CooldownHelper.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.shared.view_helpers.CooldownHelper.CooldownHelper — DECLARES_METHOD → gui.shared.view_helpers.CooldownHelper.CooldownHelper._cancelCallback (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper.CooldownHelper — DECLARES_METHOD → gui.shared.view_helpers.CooldownHelper.CooldownHelper._checkCooldowns (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper.CooldownHelper — DECLARES_METHOD → gui.shared.view_helpers.CooldownHelper.CooldownHelper._handleSetCoolDown (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper.CooldownHelper — DECLARES_METHOD → gui.shared.view_helpers.CooldownHelper.CooldownHelper._loadCallback (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper.CooldownHelper — DECLARES_METHOD → gui.shared.view_helpers.CooldownHelper.CooldownHelper._onCooldownTimeLeft (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper.CooldownHelper — DECLARES_METHOD → gui.shared.view_helpers.CooldownHelper.CooldownHelper.isInCooldown (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper.CooldownHelper — DECLARES_METHOD → gui.shared.view_helpers.CooldownHelper.CooldownHelper.start (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper.CooldownHelper — DECLARES_METHOD → gui.shared.view_helpers.CooldownHelper.CooldownHelper.stop (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper.CooldownHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.CooldownHelper.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.CooldownHelper — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.view_helpers.CooldownHelper — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:50Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
