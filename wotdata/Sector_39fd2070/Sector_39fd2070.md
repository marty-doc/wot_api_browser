# Sector runtime API

- Module: Sector
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:48Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### Sector

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BORDER_VISUALISATION_DASH_DIMENSIONS", 
    "BORDER_VISUALISATION_GAP_LENGTH", 
    "BigWorld", 
    "ID_IN_PLAYER_GROUP_TO_MAP_ACTIVITY_LEAD_TIME", 
    "LOG_DEBUG", 
    "MapActivities", 
    "Math", 
    "SECTOR_LOCATION_TO_MAP_ACTIVITY", 
    "SECTOR_STATE", 
    "Sector", 
    "absolute_import", 
    "g_replayEvents", 
    "items", 
    "partial"
  ]
}

### Sector.BORDER_VISUALISATION_GAP_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Sector.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Sector.SECTOR_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BOMBING", 
    "CAPTURED", 
    "CLOSED", 
    "OPEN", 
    "TRANSITION"
  ], 
  "bases": []
}

### Sector.Sector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_Sector__cancelCallback", 
    "_Sector__explosionFinished", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "setSectorBombing", 
    "set_lengthX", 
    "set_lengthZ", 
    "set_state", 
    "showBomb", 
    "startSectorBombingMapActivities"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### Sector.Sector._Sector__cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector"
}

### Sector.Sector._Sector__explosionFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector"
}

### Sector.Sector.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector"
}

### Sector.Sector.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector"
}

### Sector.Sector.setSectorBombing

- Kind: method
- Signature: (self, position, dir_, effectsIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector"
}

### Sector.Sector.set_lengthX

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector"
}

### Sector.Sector.set_lengthZ

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector"
}

### Sector.Sector.set_state

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector"
}

### Sector.Sector.showBomb

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector"
}

### Sector.Sector.startSectorBombingMapActivities

- Kind: method
- Signature: (self, actualTargetTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Sector.Sector"
}

### Sector.g_replayEvents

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

### Sector.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Sector.Sector — DECLARES_METHOD → Sector.Sector._Sector__cancelCallback (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector._Sector__explosionFinished (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector.onEnterWorld (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector.onLeaveWorld (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector.setSectorBombing (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector.set_lengthX (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector.set_lengthZ (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector.set_state (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector.showBomb (Runtime class dictionary)
- Sector.Sector — DECLARES_METHOD → Sector.Sector.startSectorBombingMapActivities (Runtime class dictionary)
- Sector.Sector — INHERITS → BigWorld.Entity (Runtime class __bases__)
- Sector.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- Sector — EXPOSES_RUNTIME_INSTANCE → ReplayEvents._ReplayEvents (Instance found in module global namespace)
- Sector — IMPORTS → BigWorld (Runtime module namespace reference)
- Sector — IMPORTS → MapActivities (Runtime module namespace reference)
- Sector — IMPORTS → Math (Runtime module namespace reference)
- Sector — IMPORTS → items (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:48Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 17 relationships.
