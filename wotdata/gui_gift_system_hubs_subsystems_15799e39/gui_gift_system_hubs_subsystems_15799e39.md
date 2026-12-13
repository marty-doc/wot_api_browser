# gui.gift_system.hubs.subsystems runtime API

- Module: gui.gift_system.hubs.subsystems
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:22Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.gift_system.hubs.subsystems

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseHubSubsystem", 
    "BaseMessegesDelayer", 
    "typing"
  ]
}

### gui.gift_system.hubs.subsystems.BaseHubSubsystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_settings", 
    "destroy", 
    "reset", 
    "updateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.gift_system.hubs.subsystems.BaseHubSubsystem.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseHubSubsystem"
}

### gui.gift_system.hubs.subsystems.BaseHubSubsystem.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseHubSubsystem"
}

### gui.gift_system.hubs.subsystems.BaseHubSubsystem.updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseHubSubsystem"
}

### gui.gift_system.hubs.subsystems.BaseMessegesDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_clearMessagesQueue", 
    "_msgHandlers", 
    "_msgQueue", 
    "_processMessagesQueue", 
    "addToQueue", 
    "destroy", 
    "isMessagesEnabled", 
    "isMessagesSuspended"
  ], 
  "bases": [
    "gui.gift_system.hubs.subsystems.BaseHubSubsystem"
  ]
}

### gui.gift_system.hubs.subsystems.BaseMessegesDelayer._clearMessagesQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseMessegesDelayer"
}

### gui.gift_system.hubs.subsystems.BaseMessegesDelayer._processMessagesQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseMessegesDelayer"
}

### gui.gift_system.hubs.subsystems.BaseMessegesDelayer.addToQueue

- Kind: method
- Signature: (self, msgType, msgData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseMessegesDelayer"
}

### gui.gift_system.hubs.subsystems.BaseMessegesDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseMessegesDelayer"
}

### gui.gift_system.hubs.subsystems.BaseMessegesDelayer.isMessagesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseMessegesDelayer"
}

### gui.gift_system.hubs.subsystems.BaseMessegesDelayer.isMessagesSuspended

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseMessegesDelayer"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.gift_system.hubs.subsystems.BaseHubSubsystem — DECLARES_METHOD → gui.gift_system.hubs.subsystems.BaseHubSubsystem.destroy (Runtime class dictionary)
- gui.gift_system.hubs.subsystems.BaseHubSubsystem — DECLARES_METHOD → gui.gift_system.hubs.subsystems.BaseHubSubsystem.reset (Runtime class dictionary)
- gui.gift_system.hubs.subsystems.BaseHubSubsystem — DECLARES_METHOD → gui.gift_system.hubs.subsystems.BaseHubSubsystem.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.subsystems.BaseHubSubsystem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.subsystems.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.subsystems.BaseMessegesDelayer._clearMessagesQueue (Runtime class dictionary)
- gui.gift_system.hubs.subsystems.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.subsystems.BaseMessegesDelayer._processMessagesQueue (Runtime class dictionary)
- gui.gift_system.hubs.subsystems.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.subsystems.BaseMessegesDelayer.addToQueue (Runtime class dictionary)
- gui.gift_system.hubs.subsystems.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.subsystems.BaseMessegesDelayer.destroy (Runtime class dictionary)
- gui.gift_system.hubs.subsystems.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.subsystems.BaseMessegesDelayer.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.subsystems.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.subsystems.BaseMessegesDelayer.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.subsystems.BaseMessegesDelayer — INHERITS → gui.gift_system.hubs.subsystems.BaseHubSubsystem (Runtime class __bases__)
- gui.gift_system.hubs.subsystems — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:46:44Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 12 relationships.
