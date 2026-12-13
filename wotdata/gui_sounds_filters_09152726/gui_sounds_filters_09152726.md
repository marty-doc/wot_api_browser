# gui.sounds.filters runtime API

- Module: gui.sounds.filters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:52Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### gui.sounds.filters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "EmptySoundFilter", 
    "Events", 
    "SoundFilters", 
    "States", 
    "StatesGroup", 
    "WWISE", 
    "WWISEBattleMattersFilter", 
    "WWISEBattlePassFilter", 
    "WWISEEventPageFilter", 
    "WWISEFilteredHangarFilter", 
    "WWISEHangarOverlayFilter", 
    "WWISEHangarTasksDailyFilter", 
    "WWISEHangarTasksFilter", 
    "WWISEHangarTasksMissionsFilter", 
    "WWISEMarathonPageFilter", 
    "_OFF_PATTERN", 
    "_ON_PATTERN", 
    "_SoundFilterAbstract", 
    "_StateKeeper", 
    "_WWISEStateAmbient", 
    "_filters", 
    "_selectFilter", 
    "_setState", 
    "_switchOverlaySoundFilter", 
    "get", 
    "getEmptyFilter", 
    "switchHangarFilteredFilter", 
    "switchHangarOverlaySoundFilter", 
    "switchVideoOverlaySoundFilter"
  ]
}

### gui.sounds.filters.CONST_CONTAINER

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

### gui.sounds.filters.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters.CONST_CONTAINER"
}

### gui.sounds.filters.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters.CONST_CONTAINER"
}

### gui.sounds.filters.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters.CONST_CONTAINER"
}

### gui.sounds.filters.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters.CONST_CONTAINER"
}

### gui.sounds.filters.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters.CONST_CONTAINER"
}

### gui.sounds.filters.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters.CONST_CONTAINER"
}

### gui.sounds.filters.EmptySoundFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.filters._SoundFilterAbstract"
  ]
}

### gui.sounds.filters.Events

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_MATTERS_ENTER", 
    "BATTLE_MATTERS_EXIT", 
    "BOB_ENTER", 
    "BOB_EXIT", 
    "MARATHON_ENTER", 
    "MARATHON_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.sounds.filters.SoundFilters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "EMPTY", 
    "FILTERED_HANGAR", 
    "FORT_FILTER", 
    "HANGAR_OVERLAY", 
    "HANGAR_PLACE_TASKS_BATTLE_MATTERS", 
    "HANGAR_PLACE_TASKS_DAILY", 
    "HANGAR_PLACE_TASKS_EVENTS", 
    "HANGAR_PLACE_TASKS_MISSIONS", 
    "MARATHON_FILTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.sounds.filters.States

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "HANGAR_FILTERED_OFF", 
    "HANGAR_FILTERED_ON", 
    "HANGAR_PLACE_GARAGE", 
    "HANGAR_PLACE_TASKS_BATTLE_MATTERS", 
    "HANGAR_PLACE_TASKS_DAILY", 
    "HANGAR_PLACE_TASKS_EVENTS", 
    "HANGAR_PLACE_TASKS_MISSIONS", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "VIDEO_OVERLAY_OFF", 
    "VIDEO_OVERLAY_ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.sounds.filters.StatesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HANGAR_FILTERED", 
    "HANGAR_PLACE", 
    "HANGAR_PLACE_BATTLE_PASS", 
    "HANGAR_PLACE_TASKS", 
    "OVERLAY_HANGAR_GENERAL", 
    "VIDEO_OVERLAY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.sounds.filters.WWISEBattleMattersFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStartState"
  ], 
  "bases": [
    "gui.sounds.filters.WWISEHangarTasksFilter"
  ]
}

### gui.sounds.filters.WWISEBattleMattersFilter._getStartState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters.WWISEBattleMattersFilter"
}

### gui.sounds.filters.WWISEBattlePassFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.filters._WWISEStateAmbient"
  ]
}

### gui.sounds.filters.WWISEEventPageFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStartState"
  ], 
  "bases": [
    "gui.sounds.filters.WWISEHangarTasksFilter"
  ]
}

### gui.sounds.filters.WWISEEventPageFilter._getStartState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters.WWISEEventPageFilter"
}

### gui.sounds.filters.WWISEFilteredHangarFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "stopView"
  ], 
  "bases": [
    "gui.sounds.filters._WWISEStateAmbient"
  ]
}

### gui.sounds.filters.WWISEFilteredHangarFilter.stopView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters.WWISEFilteredHangarFilter"
}

### gui.sounds.filters.WWISEHangarOverlayFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.filters._WWISEStateAmbient"
  ]
}

### gui.sounds.filters.WWISEHangarTasksDailyFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStartState"
  ], 
  "bases": [
    "gui.sounds.filters.WWISEHangarTasksFilter"
  ]
}

### gui.sounds.filters.WWISEHangarTasksDailyFilter._getStartState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters.WWISEHangarTasksDailyFilter"
}

### gui.sounds.filters.WWISEHangarTasksFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getStopState"
  ], 
  "bases": [
    "gui.sounds.filters._WWISEStateAmbient"
  ]
}

### gui.sounds.filters.WWISEHangarTasksFilter._getStopState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters.WWISEHangarTasksFilter"
}

### gui.sounds.filters.WWISEHangarTasksMissionsFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStartState"
  ], 
  "bases": [
    "gui.sounds.filters.WWISEHangarTasksFilter"
  ]
}

### gui.sounds.filters.WWISEHangarTasksMissionsFilter._getStartState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters.WWISEHangarTasksMissionsFilter"
}

### gui.sounds.filters.WWISEMarathonPageFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getStartState", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.filters.WWISEHangarTasksFilter"
  ]
}

### gui.sounds.filters.WWISEMarathonPageFilter._getStartState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters.WWISEMarathonPageFilter"
}

### gui.sounds.filters.WWISEMarathonPageFilter.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters.WWISEMarathonPageFilter"
}

### gui.sounds.filters.WWISEMarathonPageFilter.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters.WWISEMarathonPageFilter"
}

### gui.sounds.filters._OFF_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.sounds.filters._ON_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.sounds.filters._SoundFilterAbstract

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "start", 
    "stop", 
    "stopView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.filters._SoundFilterAbstract.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters._SoundFilterAbstract"
}

### gui.sounds.filters._SoundFilterAbstract.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters._SoundFilterAbstract"
}

### gui.sounds.filters._SoundFilterAbstract.stopView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters._SoundFilterAbstract"
}

### gui.sounds.filters._StateKeeper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_StateKeeper__stateHoldersCounts", 
    "checkinHolder", 
    "checkoutHolder"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.filters._StateKeeper.checkinHolder

- Kind: method
- Signature: (cls, stateName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters._StateKeeper"
}

### gui.sounds.filters._StateKeeper.checkoutHolder

- Kind: method
- Signature: (cls, stateName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters._StateKeeper"
}

### gui.sounds.filters._WWISEStateAmbient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getStartState", 
    "_getStopState", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.filters._SoundFilterAbstract"
  ]
}

### gui.sounds.filters._WWISEStateAmbient._getStartState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters._WWISEStateAmbient"
}

### gui.sounds.filters._WWISEStateAmbient._getStopState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters._WWISEStateAmbient"
}

### gui.sounds.filters._WWISEStateAmbient.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters._WWISEStateAmbient"
}

### gui.sounds.filters._WWISEStateAmbient.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.filters._WWISEStateAmbient"
}

### gui.sounds.filters._selectFilter

- Kind: function
- Signature: (wwise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.sounds.filters._setState

- Kind: function
- Signature: (stateGroup, stateName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.sounds.filters._switchOverlaySoundFilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.sounds.filters.get

- Kind: function
- Signature: (filterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.sounds.filters.getEmptyFilter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.sounds.filters.switchHangarFilteredFilter

- Kind: function
- Signature: (on=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.sounds.filters.switchHangarOverlaySoundFilter

- Kind: function
- Signature: (on=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.sounds.filters.switchVideoOverlaySoundFilter

- Kind: function
- Signature: (on=True)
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

- gui.sounds.filters.CONST_CONTAINER — DECLARES_METHOD → gui.sounds.filters.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.sounds.filters.CONST_CONTAINER — DECLARES_METHOD → gui.sounds.filters.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.sounds.filters.CONST_CONTAINER — DECLARES_METHOD → gui.sounds.filters.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.sounds.filters.CONST_CONTAINER — DECLARES_METHOD → gui.sounds.filters.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.sounds.filters.CONST_CONTAINER — DECLARES_METHOD → gui.sounds.filters.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.sounds.filters.CONST_CONTAINER — DECLARES_METHOD → gui.sounds.filters.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.sounds.filters.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.filters.EmptySoundFilter — INHERITS → gui.sounds.filters._SoundFilterAbstract (Runtime class __bases__)
- gui.sounds.filters.Events — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.filters.SoundFilters — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.filters.StatesGroup — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.filters.States — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.filters.WWISEBattleMattersFilter — DECLARES_METHOD → gui.sounds.filters.WWISEBattleMattersFilter._getStartState (Runtime class dictionary)
- gui.sounds.filters.WWISEBattleMattersFilter — INHERITS → gui.sounds.filters.WWISEHangarTasksFilter (Runtime class __bases__)
- gui.sounds.filters.WWISEBattlePassFilter — INHERITS → gui.sounds.filters._WWISEStateAmbient (Runtime class __bases__)
- gui.sounds.filters.WWISEEventPageFilter — DECLARES_METHOD → gui.sounds.filters.WWISEEventPageFilter._getStartState (Runtime class dictionary)
- gui.sounds.filters.WWISEEventPageFilter — INHERITS → gui.sounds.filters.WWISEHangarTasksFilter (Runtime class __bases__)
- gui.sounds.filters.WWISEFilteredHangarFilter — DECLARES_METHOD → gui.sounds.filters.WWISEFilteredHangarFilter.stopView (Runtime class dictionary)
- gui.sounds.filters.WWISEFilteredHangarFilter — INHERITS → gui.sounds.filters._WWISEStateAmbient (Runtime class __bases__)
- gui.sounds.filters.WWISEHangarOverlayFilter — INHERITS → gui.sounds.filters._WWISEStateAmbient (Runtime class __bases__)
- gui.sounds.filters.WWISEHangarTasksDailyFilter — DECLARES_METHOD → gui.sounds.filters.WWISEHangarTasksDailyFilter._getStartState (Runtime class dictionary)
- gui.sounds.filters.WWISEHangarTasksDailyFilter — INHERITS → gui.sounds.filters.WWISEHangarTasksFilter (Runtime class __bases__)
- gui.sounds.filters.WWISEHangarTasksFilter — DECLARES_METHOD → gui.sounds.filters.WWISEHangarTasksFilter._getStopState (Runtime class dictionary)
- gui.sounds.filters.WWISEHangarTasksFilter — INHERITS → gui.sounds.filters._WWISEStateAmbient (Runtime class __bases__)
- gui.sounds.filters.WWISEHangarTasksMissionsFilter — DECLARES_METHOD → gui.sounds.filters.WWISEHangarTasksMissionsFilter._getStartState (Runtime class dictionary)
- gui.sounds.filters.WWISEHangarTasksMissionsFilter — INHERITS → gui.sounds.filters.WWISEHangarTasksFilter (Runtime class __bases__)
- gui.sounds.filters.WWISEMarathonPageFilter — DECLARES_METHOD → gui.sounds.filters.WWISEMarathonPageFilter._getStartState (Runtime class dictionary)
- gui.sounds.filters.WWISEMarathonPageFilter — DECLARES_METHOD → gui.sounds.filters.WWISEMarathonPageFilter.start (Runtime class dictionary)
- gui.sounds.filters.WWISEMarathonPageFilter — DECLARES_METHOD → gui.sounds.filters.WWISEMarathonPageFilter.stop (Runtime class dictionary)
- gui.sounds.filters.WWISEMarathonPageFilter — INHERITS → gui.sounds.filters.WWISEHangarTasksFilter (Runtime class __bases__)
- gui.sounds.filters._SoundFilterAbstract — DECLARES_METHOD → gui.sounds.filters._SoundFilterAbstract.start (Runtime class dictionary)
- gui.sounds.filters._SoundFilterAbstract — DECLARES_METHOD → gui.sounds.filters._SoundFilterAbstract.stop (Runtime class dictionary)
- gui.sounds.filters._SoundFilterAbstract — DECLARES_METHOD → gui.sounds.filters._SoundFilterAbstract.stopView (Runtime class dictionary)
- gui.sounds.filters._SoundFilterAbstract — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.filters._StateKeeper — DECLARES_METHOD → gui.sounds.filters._StateKeeper.checkinHolder (Runtime class dictionary)
- gui.sounds.filters._StateKeeper — DECLARES_METHOD → gui.sounds.filters._StateKeeper.checkoutHolder (Runtime class dictionary)
- gui.sounds.filters._StateKeeper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.filters._WWISEStateAmbient — DECLARES_METHOD → gui.sounds.filters._WWISEStateAmbient._getStartState (Runtime class dictionary)
- gui.sounds.filters._WWISEStateAmbient — DECLARES_METHOD → gui.sounds.filters._WWISEStateAmbient._getStopState (Runtime class dictionary)
- gui.sounds.filters._WWISEStateAmbient — DECLARES_METHOD → gui.sounds.filters._WWISEStateAmbient.start (Runtime class dictionary)
- gui.sounds.filters._WWISEStateAmbient — DECLARES_METHOD → gui.sounds.filters._WWISEStateAmbient.stop (Runtime class dictionary)
- gui.sounds.filters._WWISEStateAmbient — INHERITS → gui.sounds.filters._SoundFilterAbstract (Runtime class __bases__)
- gui.sounds.filters — IMPORTS → WWISE (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:52Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 43 relationships.
