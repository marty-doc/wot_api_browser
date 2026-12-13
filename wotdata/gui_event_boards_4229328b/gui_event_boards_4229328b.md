# gui.event_boards runtime API

- Module: gui.event_boards
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:27Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.event_boards

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "IEventBoardController", 
    "event_boards_controller", 
    "event_boards_items", 
    "event_boards_timer", 
    "getEventServicesConfig", 
    "listener", 
    "settings"
  ]
}

### gui.event_boards.IEventBoardController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "cleanEventsData", 
    "getEvents", 
    "getEventsSettingsData", 
    "getHangarFlag", 
    "getHangarFlagData", 
    "getLeaderboard", 
    "getMyEventsTopData", 
    "getMyLeaderboardInfo", 
    "getPlayerEventsData", 
    "getPlayerProgression", 
    "hasEvents", 
    "isElenQuestsStatusWrong", 
    "joinEvent", 
    "leaveEvent", 
    "updateHangarFlag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.IEventBoardController.cleanEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.IEventBoardController"
}

### gui.event_boards.IEventBoardController.getEvents

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.IEventBoardController"
}

### gui.event_boards.IEventBoardController.getEventsSettingsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.IEventBoardController"
}

### gui.event_boards.IEventBoardController.getHangarFlag

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.IEventBoardController"
}

### gui.event_boards.IEventBoardController.getHangarFlagData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.IEventBoardController"
}

### gui.event_boards.IEventBoardController.getLeaderboard

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.IEventBoardController"
}

### gui.event_boards.IEventBoardController.getMyEventsTopData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.IEventBoardController"
}

### gui.event_boards.IEventBoardController.getMyLeaderboardInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.IEventBoardController"
}

### gui.event_boards.IEventBoardController.getPlayerEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.IEventBoardController"
}

### gui.event_boards.IEventBoardController.getPlayerProgression

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.IEventBoardController"
}

### gui.event_boards.IEventBoardController.hasEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.IEventBoardController"
}

### gui.event_boards.IEventBoardController.isElenQuestsStatusWrong

- Kind: method
- Signature: (self, currentEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.IEventBoardController"
}

### gui.event_boards.IEventBoardController.joinEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.IEventBoardController"
}

### gui.event_boards.IEventBoardController.leaveEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.IEventBoardController"
}

### gui.event_boards.IEventBoardController.updateHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.IEventBoardController"
}

### gui.event_boards.getEventServicesConfig

- Kind: function
- Signature: (manager)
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

- gui.event_boards.IEventBoardController — DECLARES_METHOD → gui.event_boards.IEventBoardController.cleanEventsData (Runtime class dictionary)
- gui.event_boards.IEventBoardController — DECLARES_METHOD → gui.event_boards.IEventBoardController.getEvents (Runtime class dictionary)
- gui.event_boards.IEventBoardController — DECLARES_METHOD → gui.event_boards.IEventBoardController.getEventsSettingsData (Runtime class dictionary)
- gui.event_boards.IEventBoardController — DECLARES_METHOD → gui.event_boards.IEventBoardController.getHangarFlag (Runtime class dictionary)
- gui.event_boards.IEventBoardController — DECLARES_METHOD → gui.event_boards.IEventBoardController.getHangarFlagData (Runtime class dictionary)
- gui.event_boards.IEventBoardController — DECLARES_METHOD → gui.event_boards.IEventBoardController.getLeaderboard (Runtime class dictionary)
- gui.event_boards.IEventBoardController — DECLARES_METHOD → gui.event_boards.IEventBoardController.getMyEventsTopData (Runtime class dictionary)
- gui.event_boards.IEventBoardController — DECLARES_METHOD → gui.event_boards.IEventBoardController.getMyLeaderboardInfo (Runtime class dictionary)
- gui.event_boards.IEventBoardController — DECLARES_METHOD → gui.event_boards.IEventBoardController.getPlayerEventsData (Runtime class dictionary)
- gui.event_boards.IEventBoardController — DECLARES_METHOD → gui.event_boards.IEventBoardController.getPlayerProgression (Runtime class dictionary)
- gui.event_boards.IEventBoardController — DECLARES_METHOD → gui.event_boards.IEventBoardController.hasEvents (Runtime class dictionary)
- gui.event_boards.IEventBoardController — DECLARES_METHOD → gui.event_boards.IEventBoardController.isElenQuestsStatusWrong (Runtime class dictionary)
- gui.event_boards.IEventBoardController — DECLARES_METHOD → gui.event_boards.IEventBoardController.joinEvent (Runtime class dictionary)
- gui.event_boards.IEventBoardController — DECLARES_METHOD → gui.event_boards.IEventBoardController.leaveEvent (Runtime class dictionary)
- gui.event_boards.IEventBoardController — DECLARES_METHOD → gui.event_boards.IEventBoardController.updateHangarFlag (Runtime class dictionary)
- gui.event_boards.IEventBoardController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards — IMPORTS → gui.event_boards.event_boards_controller (Runtime module namespace reference)
- gui.event_boards — IMPORTS → gui.event_boards.event_boards_items (Runtime module namespace reference)
- gui.event_boards — IMPORTS → gui.event_boards.event_boards_timer (Runtime module namespace reference)
- gui.event_boards — IMPORTS → gui.event_boards.listener (Runtime module namespace reference)
- gui.event_boards — IMPORTS → gui.event_boards.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:27Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 21 relationships.
