# SMDetectionDelayObservableComponent runtime API

- Module: SMDetectionDelayObservableComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:07Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### SMDetectionDelayObservableComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AwarenessState", 
    "DynamicScriptComponent", 
    "Event", 
    "SMDetectionDelayObservableComponent", 
    "absolute_import", 
    "viewitems"
  ]
}

### SMDetectionDelayObservableComponent.AwarenessState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "NOT_SPOTTED", 
    "SPOTTED", 
    "SPOTTING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### SMDetectionDelayObservableComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### SMDetectionDelayObservableComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDetectionDelayObservableComponent.DynamicScriptComponent"
}

### SMDetectionDelayObservableComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDetectionDelayObservableComponent.DynamicScriptComponent"
}

### SMDetectionDelayObservableComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDetectionDelayObservableComponent.DynamicScriptComponent"
}

### SMDetectionDelayObservableComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDetectionDelayObservableComponent.DynamicScriptComponent"
}

### SMDetectionDelayObservableComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDetectionDelayObservableComponent.DynamicScriptComponent"
}

### SMDetectionDelayObservableComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDetectionDelayObservableComponent.DynamicScriptComponent"
}

### SMDetectionDelayObservableComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDetectionDelayObservableComponent.DynamicScriptComponent"
}

### SMDetectionDelayObservableComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDetectionDelayObservableComponent.DynamicScriptComponent"
}

### SMDetectionDelayObservableComponent.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### SMDetectionDelayObservableComponent.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDetectionDelayObservableComponent.Event"
}

### SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onAwarenessStateChanged", 
    "onTimersChange", 
    "set_timers"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent.set_timers

- Kind: method
- Signature: (self, prevValues)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent"
}

### SMDetectionDelayObservableComponent.viewitems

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

- SMDetectionDelayObservableComponent.AwarenessState — INHERITS → enum.IntEnum (Runtime class __bases__)
- SMDetectionDelayObservableComponent.DynamicScriptComponent — DECLARES_METHOD → SMDetectionDelayObservableComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMDetectionDelayObservableComponent.DynamicScriptComponent — DECLARES_METHOD → SMDetectionDelayObservableComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMDetectionDelayObservableComponent.DynamicScriptComponent — DECLARES_METHOD → SMDetectionDelayObservableComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMDetectionDelayObservableComponent.DynamicScriptComponent — DECLARES_METHOD → SMDetectionDelayObservableComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMDetectionDelayObservableComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMDetectionDelayObservableComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMDetectionDelayObservableComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMDetectionDelayObservableComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- SMDetectionDelayObservableComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMDetectionDelayObservableComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMDetectionDelayObservableComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMDetectionDelayObservableComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMDetectionDelayObservableComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMDetectionDelayObservableComponent.Event — DECLARES_METHOD → SMDetectionDelayObservableComponent.Event.clear (Runtime class dictionary)
- SMDetectionDelayObservableComponent.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent — DECLARES_METHOD → SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent.set_timers (Runtime class dictionary)
- SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:07Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 14 relationships.
