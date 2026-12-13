# gui.game_loading.state_machine.states.components.status_text runtime API

- Module: gui.game_loading.state_machine.states.components.status_text
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:19Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### gui.game_loading.state_machine.states.components.status_text

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseTickingState", 
    "BaseViewResourcesTickingState", 
    "LoadingMilestoneModel", 
    "MilestoneStatusTextStateComponent", 
    "Milestones", 
    "MilestonesTypes", 
    "StateEvent", 
    "StateFlags", 
    "StatusTextMilestonesHandler", 
    "StatusTextStateComponent", 
    "TickingMode", 
    "_logger", 
    "game_loading_bindings", 
    "loggers", 
    "typing"
  ]
}

### gui.game_loading.state_machine.states.components.status_text.BaseTickingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_isSelfTicking", 
    "_nextTickTime", 
    "_onCompleteEvent", 
    "_onEntered", 
    "_onExited", 
    "_runSelfTick", 
    "_runTick", 
    "_start", 
    "_startTicker", 
    "_stepNumber", 
    "_stop", 
    "_stopTicker", 
    "_stopped", 
    "_task", 
    "_ticker", 
    "_tickingMode", 
    "clear", 
    "manualTick", 
    "timeLeft"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

### gui.game_loading.state_machine.states.components.status_text.BaseTickingState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.BaseTickingState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.BaseTickingState._runSelfTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.BaseTickingState._runTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.BaseTickingState._start

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.BaseTickingState._startTicker

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.BaseTickingState._stop

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.BaseTickingState._stopTicker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.BaseTickingState._task

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.BaseTickingState.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.BaseTickingState.manualTick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.BaseTickingState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_beforeView", 
    "_minDurationEventTime", 
    "_onMinDurationTimeReached", 
    "_overriddenViewTime", 
    "_resources", 
    "_selectResource", 
    "_stop", 
    "_task", 
    "_view"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseTickingState"
  ]
}

### gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState._beforeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState._onMinDurationTimeReached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState._selectResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState._task

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState._view

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState"
}

### gui.game_loading.state_machine.states.components.status_text.LoadingMilestoneModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "forceApply", 
    "name", 
    "percent", 
    "status"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_milestone", 
    "_milestonesHandler", 
    "_onMilestoneReached", 
    "_onMilestoneTypeChanged", 
    "_retainMilestones", 
    "_setStatus", 
    "_start", 
    "_stop", 
    "_task", 
    "setRetainMilestones"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseTickingState"
  ]
}

### gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent._onMilestoneReached

- Kind: method
- Signature: (self, newMilestone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent"
}

### gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent._onMilestoneTypeChanged

- Kind: method
- Signature: (self, newMilestone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent"
}

### gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent._setStatus

- Kind: method
- Signature: (newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent"
}

### gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent._start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent"
}

### gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent"
}

### gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent._task

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent"
}

### gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent.setRetainMilestones

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent"
}

### gui.game_loading.state_machine.states.components.status_text.Milestones

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

### gui.game_loading.state_machine.states.components.status_text.MilestonesTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT", 
    "STANDARD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

### gui.game_loading.state_machine.states.components.status_text.StateEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_StateEvent__arguments", 
    "getArgument"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.state_machine.states.components.status_text.StateEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.StateEvent"
}

### gui.game_loading.state_machine.states.components.status_text.StateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.state_machine.states.components.status_text.StatusTextMilestonesHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler"
  ]
}

### gui.game_loading.state_machine.states.components.status_text.StatusTextStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_view"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
  ]
}

### gui.game_loading.state_machine.states.components.status_text.StatusTextStateComponent._view

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.status_text.StatusTextStateComponent"
}

### gui.game_loading.state_machine.states.components.status_text.TickingMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BOTH", 
    "MANUAL", 
    "SELF_TICKING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.game_loading.state_machine.states.components.status_text._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_loading.state_machine.states.components.status_text.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.BaseTickingState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.BaseTickingState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.BaseTickingState._runSelfTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.BaseTickingState._runTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.BaseTickingState._start (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.BaseTickingState._startTicker (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.BaseTickingState._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.BaseTickingState._stopTicker (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.BaseTickingState._task (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.BaseTickingState.clear (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.BaseTickingState.manualTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.BaseTickingState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.components.status_text.BaseTickingState.timeLeft (Runtime property descriptor)
- gui.game_loading.state_machine.states.components.status_text.BaseTickingState — INHERITS → gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState._beforeView (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState._onMinDurationTimeReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState._selectResource (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState._task (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState._view (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.BaseViewResourcesTickingState — INHERITS → gui.game_loading.state_machine.states.base.BaseTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.status_text.LoadingMilestoneModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent._onMilestoneReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent._onMilestoneTypeChanged (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent._setStatus (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent._start (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent._task (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent.setRetainMilestones (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent — INHERITS → gui.game_loading.state_machine.states.base.BaseTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.status_text.MilestonesTypes — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.status_text.MilestonesTypes — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.status_text.Milestones — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.status_text.Milestones — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.status_text.StateEvent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.StateEvent.getArgument (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.StateEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.status_text.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.status_text.StatusTextMilestonesHandler — INHERITS → gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.status_text.StatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.status_text.StatusTextStateComponent._view (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.status_text.StatusTextStateComponent — INHERITS → gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.status_text.TickingMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.status_text — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.components.status_text — IMPORTS → game_loading_bindings (Runtime module namespace reference)
- gui.game_loading.state_machine.states.components.status_text — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.states.components.status_text — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:46:18Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 44 relationships.
