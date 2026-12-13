# one_time_gift.gui.messages runtime API

- Module: one_time_gift.gui.messages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:53Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### one_time_gift.gui.messages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ISystemMessages", 
    "NotificationPriorityLevel", 
    "OTG_ERROR_CODES", 
    "R", 
    "SystemMessages", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "pushOTGErrorNotificationFromCode", 
    "pushOTGNotActiveErrorNotification", 
    "pushOTGNotAvailableErrorNotification", 
    "pushOTGRewardReceivedErrorNotification"
  ]
}

### one_time_gift.gui.messages.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.messages.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.messages.ISystemMessages"
}

### one_time_gift.gui.messages.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.messages.ISystemMessages"
}

### one_time_gift.gui.messages.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.messages.ISystemMessages"
}

### one_time_gift.gui.messages.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.messages.ISystemMessages"
}

### one_time_gift.gui.messages.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.messages.ISystemMessages"
}

### one_time_gift.gui.messages.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.messages.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.messages.NotificationPriorityLevel"
}

### one_time_gift.gui.messages.OTG_ERROR_CODES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DISABLED", 
    "NOT_ACTIVE", 
    "NOT_AVAILABLE", 
    "NOT_OWNED", 
    "RENTED", 
    "REWARD_RECEIVED", 
    "WRONG_ARGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.messages.pushOTGErrorNotificationFromCode

- Kind: function
- Signature: (errStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.messages.pushOTGNotActiveErrorNotification

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.messages.pushOTGNotAvailableErrorNotification

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.messages.pushOTGRewardReceivedErrorNotification

- Kind: function
- Signature: (*args, **kwargs)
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

- one_time_gift.gui.messages.ISystemMessages — DECLARES_METHOD → one_time_gift.gui.messages.ISystemMessages.destroy (Runtime class dictionary)
- one_time_gift.gui.messages.ISystemMessages — DECLARES_METHOD → one_time_gift.gui.messages.ISystemMessages.init (Runtime class dictionary)
- one_time_gift.gui.messages.ISystemMessages — DECLARES_METHOD → one_time_gift.gui.messages.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- one_time_gift.gui.messages.ISystemMessages — DECLARES_METHOD → one_time_gift.gui.messages.ISystemMessages.pushMessage (Runtime class dictionary)
- one_time_gift.gui.messages.ISystemMessages — DECLARES_PROPERTY → one_time_gift.gui.messages.ISystemMessages.proto (Runtime property descriptor)
- one_time_gift.gui.messages.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.messages.NotificationPriorityLevel — DECLARES_METHOD → one_time_gift.gui.messages.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- one_time_gift.gui.messages.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.messages.OTG_ERROR_CODES — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.messages — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- one_time_gift.gui.messages — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- one_time_gift.gui.messages — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:53Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 12 relationships.
