# tutorial.data.events runtime API

- Module: tutorial.data.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:00Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### tutorial.data.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "ClickEvent", 
    "ClickOutsideEvent", 
    "DisableEvent", 
    "EnableEvent", 
    "EnabledChangeEvent", 
    "EscEvent", 
    "GuiEventType", 
    "HasTargetID", 
    "VisibleChangeEvent", 
    "_Event", 
    "_StateNames", 
    "absolute_import"
  ]
}

### tutorial.data.events.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.events.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.events.CONST_CONTAINER"
}

### tutorial.data.events.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.events.CONST_CONTAINER"
}

### tutorial.data.events.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.events.CONST_CONTAINER"
}

### tutorial.data.events.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.events.CONST_CONTAINER"
}

### tutorial.data.events.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.events.CONST_CONTAINER"
}

### tutorial.data.events.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.events.CONST_CONTAINER"
}

### tutorial.data.events.ClickEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

### tutorial.data.events.ClickOutsideEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

### tutorial.data.events.DisableEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

### tutorial.data.events.EnableEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

### tutorial.data.events.EnabledChangeEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getStateName", 
    "getStateValue"
  ], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

### tutorial.data.events.EnabledChangeEvent.getStateName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.events.EnabledChangeEvent"
}

### tutorial.data.events.EnabledChangeEvent.getStateValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.events.EnabledChangeEvent"
}

### tutorial.data.events.EscEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

### tutorial.data.events.GuiEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CLICK", 
    "CLICK_OUTSIDE", 
    "DISABLE", 
    "ENABLE", 
    "ENABLED_CHANGE", 
    "ESC", 
    "VISIBLE_CHANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.events.HasTargetID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getTargetID", 
    "setTargetID"
  ], 
  "bases": [
    "tutorial.data.has_id.IHasTargetID"
  ]
}

### tutorial.data.events.HasTargetID.getTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.events.HasTargetID"
}

### tutorial.data.events.HasTargetID.setTargetID

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.events.HasTargetID"
}

### tutorial.data.events.VisibleChangeEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getStateName", 
    "getStateValue"
  ], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

### tutorial.data.events.VisibleChangeEvent.getStateName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.events.VisibleChangeEvent"
}

### tutorial.data.events.VisibleChangeEvent.getStateValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.events.VisibleChangeEvent"
}

### tutorial.data.events._Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActionCriteria", 
    "getEventType"
  ], 
  "bases": [
    "tutorial.data.has_id.HasTargetID"
  ]
}

### tutorial.data.events._Event.getActionCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.events._Event"
}

### tutorial.data.events._Event.getEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.events._Event"
}

### tutorial.data.events._StateNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ENABLED", 
    "VISIBLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.data.events.CONST_CONTAINER — DECLARES_METHOD → tutorial.data.events.CONST_CONTAINER.ALL (Runtime class dictionary)
- tutorial.data.events.CONST_CONTAINER — DECLARES_METHOD → tutorial.data.events.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- tutorial.data.events.CONST_CONTAINER — DECLARES_METHOD → tutorial.data.events.CONST_CONTAINER.getIterator (Runtime class dictionary)
- tutorial.data.events.CONST_CONTAINER — DECLARES_METHOD → tutorial.data.events.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- tutorial.data.events.CONST_CONTAINER — DECLARES_METHOD → tutorial.data.events.CONST_CONTAINER.hasKey (Runtime class dictionary)
- tutorial.data.events.CONST_CONTAINER — DECLARES_METHOD → tutorial.data.events.CONST_CONTAINER.hasValue (Runtime class dictionary)
- tutorial.data.events.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.data.events.ClickEvent — INHERITS → tutorial.data.events._Event (Runtime class __bases__)
- tutorial.data.events.ClickOutsideEvent — INHERITS → tutorial.data.events._Event (Runtime class __bases__)
- tutorial.data.events.DisableEvent — INHERITS → tutorial.data.events._Event (Runtime class __bases__)
- tutorial.data.events.EnableEvent — INHERITS → tutorial.data.events._Event (Runtime class __bases__)
- tutorial.data.events.EnabledChangeEvent — DECLARES_METHOD → tutorial.data.events.EnabledChangeEvent.getStateName (Runtime class dictionary)
- tutorial.data.events.EnabledChangeEvent — DECLARES_METHOD → tutorial.data.events.EnabledChangeEvent.getStateValue (Runtime class dictionary)
- tutorial.data.events.EnabledChangeEvent — INHERITS → tutorial.data.events._Event (Runtime class __bases__)
- tutorial.data.events.EscEvent — INHERITS → tutorial.data.events._Event (Runtime class __bases__)
- tutorial.data.events.GuiEventType — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.data.events.HasTargetID — DECLARES_METHOD → tutorial.data.events.HasTargetID.getTargetID (Runtime class dictionary)
- tutorial.data.events.HasTargetID — DECLARES_METHOD → tutorial.data.events.HasTargetID.setTargetID (Runtime class dictionary)
- tutorial.data.events.HasTargetID — INHERITS → tutorial.data.has_id.IHasTargetID (Runtime class __bases__)
- tutorial.data.events.VisibleChangeEvent — DECLARES_METHOD → tutorial.data.events.VisibleChangeEvent.getStateName (Runtime class dictionary)
- tutorial.data.events.VisibleChangeEvent — DECLARES_METHOD → tutorial.data.events.VisibleChangeEvent.getStateValue (Runtime class dictionary)
- tutorial.data.events.VisibleChangeEvent — INHERITS → tutorial.data.events._Event (Runtime class __bases__)
- tutorial.data.events._Event — DECLARES_METHOD → tutorial.data.events._Event.getActionCriteria (Runtime class dictionary)
- tutorial.data.events._Event — DECLARES_METHOD → tutorial.data.events._Event.getEventType (Runtime class dictionary)
- tutorial.data.events._Event — INHERITS → tutorial.data.has_id.HasTargetID (Runtime class __bases__)
- tutorial.data.events._StateNames — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:00Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 26 relationships.
