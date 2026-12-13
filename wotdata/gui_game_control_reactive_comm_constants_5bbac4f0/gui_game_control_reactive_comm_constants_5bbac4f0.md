# gui.game_control.reactive_comm.constants runtime API

- Module: gui.game_control.reactive_comm.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:07Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.game_control.reactive_comm.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CHANNEL_UNSUBSCRIPTION_DELAY", 
    "Enum", 
    "MAX_CHANNEL_HISTORY", 
    "SubscriptionClientStatus", 
    "SubscriptionCloseReason", 
    "SubscriptionCommand", 
    "SubscriptionServerStatus", 
    "absolute_import", 
    "unique"
  ]
}

### gui.game_control.reactive_comm.constants.CHANNEL_UNSUBSCRIPTION_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.reactive_comm.constants.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.reactive_comm.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.constants.Enum"
}

### gui.game_control.reactive_comm.constants.MAX_CHANNEL_HISTORY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.reactive_comm.constants.SubscriptionClientStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AlreadySubscribed", 
    "Disabled", 
    "InvalidObject", 
    "NameNotAllowed", 
    "NotExists", 
    "Subscribed", 
    "Subscribing", 
    "Unsubscribed", 
    "Unsubscribing", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.reactive_comm.constants.SubscriptionCloseReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "Cancel", 
    "Deleted", 
    "Request", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.reactive_comm.constants.SubscriptionCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "GetLast", 
    "Subscribe", 
    "Unsubscribe", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.reactive_comm.constants.SubscriptionServerStatus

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

### gui.game_control.reactive_comm.constants.SubscriptionServerStatus.fromString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.constants.SubscriptionServerStatus"
}

### gui.game_control.reactive_comm.constants.unique

- Kind: function
- Signature: (enumeration)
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

- gui.game_control.reactive_comm.constants.Enum — DECLARES_METHOD → gui.game_control.reactive_comm.constants.Enum._convert (Runtime class dictionary)
- gui.game_control.reactive_comm.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.constants.SubscriptionClientStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.reactive_comm.constants.SubscriptionCloseReason — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.reactive_comm.constants.SubscriptionCommand — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.reactive_comm.constants.SubscriptionServerStatus — DECLARES_METHOD → gui.game_control.reactive_comm.constants.SubscriptionServerStatus.fromString (Runtime class dictionary)
- gui.game_control.reactive_comm.constants.SubscriptionServerStatus — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:51Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 7 relationships.
