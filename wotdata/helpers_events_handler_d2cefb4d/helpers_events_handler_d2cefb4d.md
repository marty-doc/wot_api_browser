# helpers.events_handler runtime API

- Module: helpers.events_handler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:17Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### helpers.events_handler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "EventsHandler", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "g_clientUpdateManager", 
    "g_eventBus"
  ]
}

### helpers.events_handler.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.events_handler.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.events_handler.EventsHandler"
}

### helpers.events_handler.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.events_handler.EventsHandler"
}

### helpers.events_handler.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.events_handler.EventsHandler"
}

### helpers.events_handler.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.events_handler.EventsHandler"
}

### helpers.events_handler.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.events_handler.EventsHandler"
}

### helpers.events_handler.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.events_handler.EventsHandler"
}

### helpers.events_handler.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.events_handler.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- helpers.events_handler.EventsHandler — DECLARES_METHOD → helpers.events_handler.EventsHandler._getCallbacks (Runtime class dictionary)
- helpers.events_handler.EventsHandler — DECLARES_METHOD → helpers.events_handler.EventsHandler._getEvents (Runtime class dictionary)
- helpers.events_handler.EventsHandler — DECLARES_METHOD → helpers.events_handler.EventsHandler._getListeners (Runtime class dictionary)
- helpers.events_handler.EventsHandler — DECLARES_METHOD → helpers.events_handler.EventsHandler._getRestrictions (Runtime class dictionary)
- helpers.events_handler.EventsHandler — DECLARES_METHOD → helpers.events_handler.EventsHandler._subscribe (Runtime class dictionary)
- helpers.events_handler.EventsHandler — DECLARES_METHOD → helpers.events_handler.EventsHandler._unsubscribe (Runtime class dictionary)
- helpers.events_handler.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.events_handler — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:17Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 8 relationships.
