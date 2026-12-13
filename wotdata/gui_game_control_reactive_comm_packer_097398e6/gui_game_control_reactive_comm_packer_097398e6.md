# gui.game_control.reactive_comm.packer runtime API

- Module: gui.game_control.reactive_comm.packer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:52Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.game_control.reactive_comm.packer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ServiceMessage", 
    "SubscriptionServerStatus", 
    "absolute_import", 
    "cbor", 
    "packCommand", 
    "typing", 
    "unpackMessage"
  ]
}

### gui.game_control.reactive_comm.packer.ServiceMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "channel", 
    "cid", 
    "data", 
    "isMessageReceived", 
    "isStatusReceived", 
    "isValid", 
    "seqid", 
    "status"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.reactive_comm.packer.ServiceMessage.isMessageReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.packer.ServiceMessage"
}

### gui.game_control.reactive_comm.packer.ServiceMessage.isStatusReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.packer.ServiceMessage"
}

### gui.game_control.reactive_comm.packer.ServiceMessage.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.packer.ServiceMessage"
}

### gui.game_control.reactive_comm.packer.SubscriptionServerStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "CachedMessage", 
    "ChannelDeleted", 
    "ChannelsLimit", 
    "NameNotAllowed", 
    "NoCachedMessage", 
    "NotExists", 
    "NotSubscribed", 
    "Subscribed", 
    "UnknownCommand", 
    "Unsubscribed", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "fromString"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.reactive_comm.packer.SubscriptionServerStatus.fromString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.packer.SubscriptionServerStatus"
}

### gui.game_control.reactive_comm.packer.packCommand

- Kind: function
- Signature: (channel, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.reactive_comm.packer.unpackMessage

- Kind: function
- Signature: (payload)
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

- gui.game_control.reactive_comm.packer.ServiceMessage — DECLARES_PROPERTY → gui.game_control.reactive_comm.packer.ServiceMessage.isMessageReceived (Runtime property descriptor)
- gui.game_control.reactive_comm.packer.ServiceMessage — DECLARES_PROPERTY → gui.game_control.reactive_comm.packer.ServiceMessage.isStatusReceived (Runtime property descriptor)
- gui.game_control.reactive_comm.packer.ServiceMessage — DECLARES_PROPERTY → gui.game_control.reactive_comm.packer.ServiceMessage.isValid (Runtime property descriptor)
- gui.game_control.reactive_comm.packer.ServiceMessage — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.packer.SubscriptionServerStatus — DECLARES_METHOD → gui.game_control.reactive_comm.packer.SubscriptionServerStatus.fromString (Runtime class dictionary)
- gui.game_control.reactive_comm.packer.SubscriptionServerStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.reactive_comm.packer — IMPORTS → cbor (Runtime module namespace reference)
- gui.game_control.reactive_comm.packer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:52Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
