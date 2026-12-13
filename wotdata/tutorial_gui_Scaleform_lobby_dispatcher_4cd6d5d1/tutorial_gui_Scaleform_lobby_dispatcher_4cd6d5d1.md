# tutorial.gui.Scaleform.lobby.dispatcher runtime API

- Module: tutorial.gui.Scaleform.lobby.dispatcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:03Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### tutorial.gui.Scaleform.lobby.dispatcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GUIDispatcher", 
    "LOG_ERROR", 
    "LOG_MEMORY", 
    "SfLobbyDispatcher", 
    "TutorialEvent", 
    "Waiting", 
    "absolute_import", 
    "g_eventBus"
  ]
}

### tutorial.gui.Scaleform.lobby.dispatcher.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "clearGUI", 
    "findGUI", 
    "refuseTraining", 
    "setDisabled", 
    "start", 
    "startTraining", 
    "stop", 
    "stopTraining"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.clearGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher"
}

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.findGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher"
}

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.refuseTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher"
}

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.setDisabled

- Kind: method
- Signature: (self, disabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher"
}

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.start

- Kind: method
- Signature: (self, loader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher"
}

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.startTraining

- Kind: method
- Signature: (self, settingsID, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher"
}

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher"
}

### tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.stopTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher"
}

### tutorial.gui.Scaleform.lobby.dispatcher.LOG_ERROR

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.gui.Scaleform.lobby.dispatcher.LOG_MEMORY

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SfLobbyDispatcher__handleStartTraining", 
    "_SfLobbyDispatcher__handleStopTraining", 
    "start", 
    "stop"
  ], 
  "bases": [
    "tutorial.gui.GUIDispatcher"
  ]
}

### tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher._SfLobbyDispatcher__handleStartTraining

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher"
}

### tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher._SfLobbyDispatcher__handleStopTraining

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher"
}

### tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher.start

- Kind: method
- Signature: (self, loader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher"
}

### tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher"
}

### tutorial.gui.Scaleform.lobby.dispatcher.TutorialEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "IMPORTANT_HINT_SHOWING", 
    "ON_ANIMATION_COMPLETE", 
    "ON_COMPONENT_FOUND", 
    "ON_COMPONENT_LOST", 
    "ON_TRIGGER_ACTIVATED", 
    "START_TRAINING", 
    "STOP_TRAINING", 
    "UPDATE_TUTORIAL_HINTS", 
    "getState"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### tutorial.gui.Scaleform.lobby.dispatcher.TutorialEvent.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.TutorialEvent"
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

### tutorial.gui.Scaleform.lobby.dispatcher.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.dispatcher.Waiting"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.gui.Scaleform.lobby.dispatcher.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.clearGUI (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.findGUI (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.refuseTraining (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.setDisabled (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.start (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.startTraining (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher.stopTraining (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.GUIDispatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher._SfLobbyDispatcher__handleStartTraining (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher._SfLobbyDispatcher__handleStopTraining (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher.start (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.SfLobbyDispatcher — INHERITS → tutorial.gui.GUIDispatcher (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.dispatcher.TutorialEvent — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.TutorialEvent.getState (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.TutorialEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.Waiting._Waiting__getWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.Waiting.cancelCallback (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.Waiting.close (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.Waiting.getSuspendedWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.Waiting.getWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.Waiting.getWaitingView (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.Waiting.hide (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.Waiting.isOpened (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.Waiting.isResumeLocked (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.Waiting.isSuspended (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.Waiting.isVisible (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.Waiting.resume (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.Waiting.rollback (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.Waiting.show (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.Waiting.snapshort (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.dispatcher.Waiting.suspend (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.dispatcher.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:03Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 34 relationships.
