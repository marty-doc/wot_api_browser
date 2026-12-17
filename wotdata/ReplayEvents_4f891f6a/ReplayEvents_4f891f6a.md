# ReplayEvents runtime API

- Module: ReplayEvents
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:46Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### ReplayEvents

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Event", 
    "_ReplayEvents", 
    "absolute_import", 
    "g_replayEvents"
  ]
}

### ReplayEvents._ReplayEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "callOnTimeWarpFinish", 
    "callOnTimeWarpStart", 
    "isLastWarpRewind", 
    "isPlaying", 
    "isRecording", 
    "isTimeWarp", 
    "onPlaying", 
    "onRecording"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ReplayEvents._ReplayEvents.callOnTimeWarpFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReplayEvents._ReplayEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ReplayEvents.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReplayEvents._ReplayEvents.callOnTimeWarpStart

- Kind: method
- Signature: (self, isRewind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReplayEvents._ReplayEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRewind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ReplayEvents.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReplayEvents._ReplayEvents.isLastWarpRewind

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayEvents._ReplayEvents"
}

### ReplayEvents._ReplayEvents.isPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayEvents._ReplayEvents"
}

### ReplayEvents._ReplayEvents.isRecording

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayEvents._ReplayEvents"
}

### ReplayEvents._ReplayEvents.isTimeWarp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayEvents._ReplayEvents"
}

### ReplayEvents._ReplayEvents.onPlaying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReplayEvents._ReplayEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ReplayEvents.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReplayEvents._ReplayEvents.onRecording

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReplayEvents._ReplayEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ReplayEvents.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReplayEvents.g_replayEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ReplayEvents._ReplayEvents — DECLARES_METHOD → ReplayEvents._ReplayEvents.callOnTimeWarpFinish (Runtime class dictionary)
- ReplayEvents._ReplayEvents — DECLARES_METHOD → ReplayEvents._ReplayEvents.callOnTimeWarpStart (Runtime class dictionary)
- ReplayEvents._ReplayEvents — DECLARES_METHOD → ReplayEvents._ReplayEvents.onPlaying (Runtime class dictionary)
- ReplayEvents._ReplayEvents — DECLARES_METHOD → ReplayEvents._ReplayEvents.onRecording (Runtime class dictionary)
- ReplayEvents._ReplayEvents — DECLARES_PROPERTY → ReplayEvents._ReplayEvents.isLastWarpRewind (Runtime property descriptor)
- ReplayEvents._ReplayEvents — DECLARES_PROPERTY → ReplayEvents._ReplayEvents.isPlaying (Runtime property descriptor)
- ReplayEvents._ReplayEvents — DECLARES_PROPERTY → ReplayEvents._ReplayEvents.isRecording (Runtime property descriptor)
- ReplayEvents._ReplayEvents — DECLARES_PROPERTY → ReplayEvents._ReplayEvents.isTimeWarp (Runtime property descriptor)
- ReplayEvents._ReplayEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- ReplayEvents — EXPOSES_RUNTIME_INSTANCE → ReplayEvents._ReplayEvents (Instance found in module global namespace)
- ReplayEvents — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:46Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
