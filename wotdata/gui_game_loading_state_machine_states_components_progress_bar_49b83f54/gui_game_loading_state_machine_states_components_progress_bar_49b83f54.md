# gui.game_loading.state_machine.states.components.progress_bar runtime API

- Module: gui.game_loading.state_machine.states.components.progress_bar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:18Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.game_loading.state_machine.states.components.progress_bar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseTickingState", 
    "MilestoneProgressBarStateComponent", 
    "ProgressBarMilestonesHandler", 
    "ProgressBarStateComponent", 
    "StateFlags", 
    "TickingMode", 
    "_logger", 
    "game_loading_bindings", 
    "loggers", 
    "typing"
  ]
}

### gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._runSelfTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._runTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._start

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._startTicker

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delay"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._stop

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._stopTicker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._task

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState.manualTick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepNumber"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState"
}

### gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getMilestoneLimit", 
    "_isLimitReached", 
    "_milestone", 
    "_milestoneLimit", 
    "_milestonesHandler", 
    "_onMilestoneReached", 
    "_onMilestoneTypeChanged", 
    "_retainMilestones", 
    "_start", 
    "_stop", 
    "setRetainMilestones"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent"
  ]
}

### gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent._getMilestoneLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent._isLimitReached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent._onMilestoneReached

- Kind: method
- Signature: (self, newMilestone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newMilestone"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent._onMilestoneTypeChanged

- Kind: method
- Signature: (self, newMilestone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newMilestone"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent._start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent.setRetainMilestones

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.ProgressBarMilestonesHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler"
  ]
}

### gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_calcProgress", 
    "_calcProgressMax", 
    "_increaseProgress", 
    "_increaseTicks", 
    "_isLimitReached", 
    "_onExited", 
    "_preferences", 
    "_progress", 
    "_progressLimit", 
    "_progressMax", 
    "_saveProgressMax", 
    "_setInitialProgress", 
    "_setProgress", 
    "_settings", 
    "_task", 
    "_ticks"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseTickingState"
  ]
}

### gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._calcProgress

- Kind: method
- Signature: (self, percent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "percent"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._calcProgressMax

- Kind: method
- Signature: (self, ticks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ticks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._increaseProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._increaseTicks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._isLimitReached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._saveProgressMax

- Kind: method
- Signature: (self, progressMax)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressMax"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._setInitialProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._setProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._task

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.components.progress_bar.StateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.game_loading.state_machine.states.components.progress_bar.TickingMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.game_loading.state_machine.states.components.progress_bar._logger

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

- gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._runSelfTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._runTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._start (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._startTicker (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._stopTicker (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState._task (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState.clear (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState.manualTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState.timeLeft (Runtime property descriptor)
- gui.game_loading.state_machine.states.components.progress_bar.BaseTickingState — INHERITS → gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent._getMilestoneLimit (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent._isLimitReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent._onMilestoneReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent._onMilestoneTypeChanged (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent._start (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent.setRetainMilestones (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent — INHERITS → gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.progress_bar.ProgressBarMilestonesHandler — INHERITS → gui.game_loading.state_machine.states.handlers.milestones.MilestonesHandler (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._calcProgress (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._calcProgressMax (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._increaseProgress (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._increaseTicks (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._isLimitReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._saveProgressMax (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._setInitialProgress (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._setProgress (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent._task (Runtime class dictionary)
- gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent — INHERITS → gui.game_loading.state_machine.states.base.BaseTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.progress_bar.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.progress_bar.TickingMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.game_loading.state_machine.states.components.progress_bar — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.components.progress_bar — IMPORTS → game_loading_bindings (Runtime module namespace reference)
- gui.game_loading.state_machine.states.components.progress_bar — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.states.components.progress_bar — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:18Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 39 relationships.
