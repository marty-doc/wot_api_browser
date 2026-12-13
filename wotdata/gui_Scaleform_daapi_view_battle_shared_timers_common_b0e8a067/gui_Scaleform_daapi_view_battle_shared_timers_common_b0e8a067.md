# gui.Scaleform.daapi.view.battle.shared.timers_common runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.timers_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:31Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.timers_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "PrecisePythonTimer", 
    "PythonTimer", 
    "TimeInterval", 
    "TimerComponent", 
    "absolute_import", 
    "decimal_round"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_PrecisePythonTimer__clearShort1stPeriodCb", 
    "_PrecisePythonTimer__interval", 
    "_PrecisePythonTimer__onShort1stPeriodFinished", 
    "_PrecisePythonTimer__short1stPeriodCbId", 
    "_setViewSnapshot", 
    "_startTick", 
    "_stopTick", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._PrecisePythonTimer__clearShort1stPeriodCb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._PrecisePythonTimer__onShort1stPeriodFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._setViewSnapshot

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._startTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._stopTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer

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

### gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer._setViewSnapshot

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer._startTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer._stopTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer._tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_TimeInterval__callbackID", 
    "_TimeInterval__interval", 
    "_TimeInterval__invoke", 
    "_TimeInterval__name", 
    "_TimeInterval__obj", 
    "isStarted", 
    "restart", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval._TimeInterval__invoke

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval.restart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_finishTime", 
    "_hideView", 
    "_secondInRow", 
    "_showView", 
    "_startTick", 
    "_startTime", 
    "_stopTick", 
    "_totalTime", 
    "_typeID", 
    "_viewID", 
    "_viewObject", 
    "clear", 
    "finishTime", 
    "hide", 
    "show", 
    "totalTime", 
    "typeID", 
    "viewID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent._hideView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent._showView

- Kind: method
- Signature: (self, isBubble)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent._startTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent._stopTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.finishTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.totalTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.typeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.viewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.decimal_round

- Kind: function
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

- gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._PrecisePythonTimer__clearShort1stPeriodCb (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._PrecisePythonTimer__onShort1stPeriodFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer._tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval._TimeInterval__invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval.isStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval.restart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.finishTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.totalTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.typeID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.viewID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_common — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:31Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 32 relationships.
