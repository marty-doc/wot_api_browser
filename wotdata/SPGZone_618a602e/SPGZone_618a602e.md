# SPGZone runtime API

- Module: SPGZone
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:43Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### SPGZone

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AreaOfEffect", 
    "BigWorld", 
    "Math", 
    "SPGZone", 
    "TriggersManager", 
    "absolute_import", 
    "math"
  ]
}

### SPGZone.AreaOfEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "MAX_LAG", 
    "_AreaOfEffect__destroyAreaGO", 
    "_AreaOfEffect__onAreaGOLoaded", 
    "_AreaOfEffect__onSettingsChanged", 
    "_AreaOfEffect__settingsCore", 
    "_adjustedDelay", 
    "_areaDestroy", 
    "_direction", 
    "_isAreaVisible", 
    "_isAttackerEnemy", 
    "_isMarkersManagerReady", 
    "_onMarkersCreated", 
    "_showArea", 
    "_showMarker", 
    "areaColor", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "sessionProvider"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "AreaOfEffect.EffectRunner"
  ]
}

### SPGZone.AreaOfEffect._AreaOfEffect__destroyAreaGO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SPGZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SPGZone.AreaOfEffect._AreaOfEffect__onAreaGOLoaded

- Kind: method
- Signature: (self, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SPGZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "objects", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SPGZone.AreaOfEffect._AreaOfEffect__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SPGZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SPGZone.AreaOfEffect._adjustedDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SPGZone.AreaOfEffect"
}

### SPGZone.AreaOfEffect._areaDestroy

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SPGZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SPGZone.AreaOfEffect._direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SPGZone.AreaOfEffect"
}

### SPGZone.AreaOfEffect._isAreaVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SPGZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SPGZone.AreaOfEffect._isAttackerEnemy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SPGZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SPGZone.AreaOfEffect._isMarkersManagerReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SPGZone.AreaOfEffect"
}

### SPGZone.AreaOfEffect._onMarkersCreated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SPGZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SPGZone.AreaOfEffect._showArea

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SPGZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SPGZone.AreaOfEffect._showMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SPGZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SPGZone.AreaOfEffect.areaColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SPGZone.AreaOfEffect"
}

### SPGZone.AreaOfEffect.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SPGZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SPGZone.AreaOfEffect.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SPGZone.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SPGZone.SPGZone

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_TRIGGER_DIRECTION_AXIS", 
    "_TRIGGER_EXIT_INTERVAL", 
    "_TRIGGER_NAME_TEMPLATE", 
    "_TRIGGER_SCALE", 
    "_removeHitPrediction", 
    "_showMarker", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onTriggerActivated", 
    "onTriggerDeactivated"
  ], 
  "bases": [
    "AreaOfEffect.AreaOfEffect", 
    "TriggersManager.ITriggerListener"
  ]
}

### SPGZone.SPGZone._removeHitPrediction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SPGZone.SPGZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SPGZone.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SPGZone.SPGZone._showMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SPGZone.SPGZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SPGZone.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SPGZone.SPGZone.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SPGZone.SPGZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SPGZone.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SPGZone.SPGZone.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SPGZone.SPGZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SPGZone.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SPGZone.SPGZone.onTriggerActivated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SPGZone.SPGZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SPGZone.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SPGZone.SPGZone.onTriggerDeactivated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SPGZone.SPGZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SPGZone.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- SPGZone.AreaOfEffect — DECLARES_METHOD → SPGZone.AreaOfEffect._AreaOfEffect__destroyAreaGO (Runtime class dictionary)
- SPGZone.AreaOfEffect — DECLARES_METHOD → SPGZone.AreaOfEffect._AreaOfEffect__onAreaGOLoaded (Runtime class dictionary)
- SPGZone.AreaOfEffect — DECLARES_METHOD → SPGZone.AreaOfEffect._AreaOfEffect__onSettingsChanged (Runtime class dictionary)
- SPGZone.AreaOfEffect — DECLARES_METHOD → SPGZone.AreaOfEffect._areaDestroy (Runtime class dictionary)
- SPGZone.AreaOfEffect — DECLARES_METHOD → SPGZone.AreaOfEffect._isAreaVisible (Runtime class dictionary)
- SPGZone.AreaOfEffect — DECLARES_METHOD → SPGZone.AreaOfEffect._isAttackerEnemy (Runtime class dictionary)
- SPGZone.AreaOfEffect — DECLARES_METHOD → SPGZone.AreaOfEffect._onMarkersCreated (Runtime class dictionary)
- SPGZone.AreaOfEffect — DECLARES_METHOD → SPGZone.AreaOfEffect._showArea (Runtime class dictionary)
- SPGZone.AreaOfEffect — DECLARES_METHOD → SPGZone.AreaOfEffect._showMarker (Runtime class dictionary)
- SPGZone.AreaOfEffect — DECLARES_METHOD → SPGZone.AreaOfEffect.onEnterWorld (Runtime class dictionary)
- SPGZone.AreaOfEffect — DECLARES_METHOD → SPGZone.AreaOfEffect.onLeaveWorld (Runtime class dictionary)
- SPGZone.AreaOfEffect — DECLARES_PROPERTY → SPGZone.AreaOfEffect._adjustedDelay (Runtime property descriptor)
- SPGZone.AreaOfEffect — DECLARES_PROPERTY → SPGZone.AreaOfEffect._direction (Runtime property descriptor)
- SPGZone.AreaOfEffect — DECLARES_PROPERTY → SPGZone.AreaOfEffect._isMarkersManagerReady (Runtime property descriptor)
- SPGZone.AreaOfEffect — DECLARES_PROPERTY → SPGZone.AreaOfEffect.areaColor (Runtime property descriptor)
- SPGZone.AreaOfEffect — INHERITS → AreaOfEffect.EffectRunner (Runtime class __bases__)
- SPGZone.AreaOfEffect — INHERITS → BigWorld.Entity (Runtime class __bases__)
- SPGZone.SPGZone — DECLARES_METHOD → SPGZone.SPGZone._removeHitPrediction (Runtime class dictionary)
- SPGZone.SPGZone — DECLARES_METHOD → SPGZone.SPGZone._showMarker (Runtime class dictionary)
- SPGZone.SPGZone — DECLARES_METHOD → SPGZone.SPGZone.onEnterWorld (Runtime class dictionary)
- SPGZone.SPGZone — DECLARES_METHOD → SPGZone.SPGZone.onLeaveWorld (Runtime class dictionary)
- SPGZone.SPGZone — DECLARES_METHOD → SPGZone.SPGZone.onTriggerActivated (Runtime class dictionary)
- SPGZone.SPGZone — DECLARES_METHOD → SPGZone.SPGZone.onTriggerDeactivated (Runtime class dictionary)
- SPGZone.SPGZone — INHERITS → AreaOfEffect.AreaOfEffect (Runtime class __bases__)
- SPGZone.SPGZone — INHERITS → TriggersManager.ITriggerListener (Runtime class __bases__)
- SPGZone — IMPORTS → BigWorld (Runtime module namespace reference)
- SPGZone — IMPORTS → Math (Runtime module namespace reference)
- SPGZone — IMPORTS → TriggersManager (Runtime module namespace reference)
- SPGZone — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:43Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 29 relationships.
