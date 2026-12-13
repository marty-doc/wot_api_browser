# gui.Scaleform.daapi.view.battle.shared.markers2d.timer runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.markers2d.timer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:24Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "MarkerTimer", 
    "PythonTimer", 
    "absolute_import", 
    "math"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_MarkerTimer__animated", 
    "_MarkerTimer__isSourceVehicle", 
    "_MarkerTimer__showCountdown", 
    "_MarkerTimer__statusID", 
    "_MarkerTimer__vehicleID", 
    "_hideView", 
    "_setViewSnapshot", 
    "_showView", 
    "getStatusID", 
    "remove"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer._hideView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer._setViewSnapshot

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer._showView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer.getStatusID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer.remove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_setViewSnapshot", 
    "_startTick", 
    "_stopTick", 
    "_tick", 
    "_timeInterval", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer._setViewSnapshot

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer._startTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer._stopTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer._tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer.getStatusID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer._tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:24Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 13 relationships.
