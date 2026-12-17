# fun_random.gui.feature.sub_systems.fun_progressions runtime API

- Module: fun_random.gui.feature.sub_systems.fun_progressions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:26Z
- Symbols: 143
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.sub_systems.fun_progressions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "FEP_PROGRESSION_EXECUTOR_QUEST_ID", 
    "FunEventType", 
    "FunMetaProgressionConfig", 
    "FunProgression", 
    "FunProgressionConfig", 
    "FunProgressions", 
    "FunTimersShifts", 
    "IEventsCache", 
    "IFunRandomController", 
    "IItemsCache", 
    "Notifiable", 
    "PROGRESSION_COUNTER_TEMPLATE", 
    "PROGRESSION_EXECUTOR_TEMPLATE", 
    "PROGRESSION_TRIGGER_TEMPLATE", 
    "PROGRESSION_UNLIMITED_COUNTER_TEMPLATE", 
    "PROGRESSION_UNLIMITED_EXECUTOR_TEMPLATE", 
    "PROGRESSION_UNLIMITED_TRIGGER_TEMPLATE", 
    "SharedEvent", 
    "SimpleNotifier", 
    "TimerNotifier", 
    "absolute_import", 
    "dependency", 
    "first", 
    "g_clientUpdateManager", 
    "time_utils", 
    "typing", 
    "viewitems"
  ]
}

### fun_random.gui.feature.sub_systems.fun_progressions.FEP_PROGRESSION_EXECUTOR_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "PROGRESSION_TICK", 
    "PROGRESSION_UPDATE", 
    "SUB_SELECTION", 
    "SUB_SETTINGS", 
    "SUB_STATUS_TICK", 
    "SUB_STATUS_UPDATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FunMetaProgressionConfig__packProgressionsConfigs", 
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunMetaProgressionConfig"
  ]
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig._FunMetaProgressionConfig__packProgressionsConfigs

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_FunProgression__funRandomController", 
    "activeStage", 
    "conditions", 
    "config", 
    "getAllBonuses", 
    "hasUnlimitedProgression", 
    "isInUnlimitedProgression", 
    "isNotifiable", 
    "resetTimer", 
    "resetTimestamp", 
    "setResetTimestamp", 
    "stages", 
    "state", 
    "statusTimer", 
    "unlimitedProgression", 
    "updateCounter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.activeStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.getAllBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/progressions.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.hasUnlimitedProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.isInUnlimitedProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.isNotifiable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.resetTimer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.resetTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.setResetTimestamp

- Kind: method
- Signature: (self, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/progressions.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.stages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.statusTimer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.unlimitedProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.updateCounter

- Kind: method
- Signature: (self, counter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "counter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/progressions.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressionConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunProgressionConfig"
  ]
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressionConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressionConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_FunProgressions__buildActiveProgression", 
    "_FunProgressions__buildProgression", 
    "_FunProgressions__eventsCache", 
    "_FunProgressions__invalidateProgressions", 
    "_FunProgressions__invokeProgressionEvent", 
    "_FunProgressions__itemsCache", 
    "_FunProgressions__onEventsSyncCompleted", 
    "_FunProgressions__onProgressionTick", 
    "_FunProgressions__onProgressionUpdate", 
    "_FunProgressions__onTokensUpdate", 
    "_FunProgressions__recalculateProgressionTimer", 
    "clear", 
    "fini", 
    "getActiveProgression", 
    "getProgressionTimer", 
    "getSettings", 
    "isProgressionExecutor", 
    "startProgressListening", 
    "stopProgressListening", 
    "updateSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunProgressions", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__buildActiveProgression

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__buildProgression

- Kind: method
- Signature: (self, pConfig, isFirst, isLast, quests, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pConfig", 
      "isFirst", 
      "isLast", 
      "quests", 
      "tokens"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__invalidateProgressions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__invokeProgressionEvent

- Kind: method
- Signature: (self, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__onEventsSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__onProgressionTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__onProgressionUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__onTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__recalculateProgressionTimer

- Kind: method
- Signature: (self, quests, newProgression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "quests", 
      "newProgression"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.getActiveProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.getProgressionTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.isProgressionExecutor

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.startProgressListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.stopProgressListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.updateSettings

- Kind: method
- Signature: (self, progressionSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressionSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.FunTimersShifts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "NOTIFICATIONS", 
    "PROGRESSION", 
    "SUB_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.hiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.notifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.progressions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.selectFunRandomBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "desiredSubModeID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "trustedSource"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.subModesHolder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.subModesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.subscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache"
}

### fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache"
}

### fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache"
}

### fun_random.gui.feature.sub_systems.fun_progressions.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.PROGRESSION_COUNTER_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.sub_systems.fun_progressions.PROGRESSION_EXECUTOR_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.sub_systems.fun_progressions.PROGRESSION_TRIGGER_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.sub_systems.fun_progressions.PROGRESSION_UNLIMITED_COUNTER_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.sub_systems.fun_progressions.PROGRESSION_UNLIMITED_EXECUTOR_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.sub_systems.fun_progressions.PROGRESSION_UNLIMITED_TRIGGER_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.sub_systems.fun_progressions.SharedEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_progressions.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### fun_random.gui.feature.sub_systems.fun_progressions.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.TimerNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### fun_random.gui.feature.sub_systems.fun_progressions.TimerNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.TimerNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_progressions.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### fun_random.gui.feature.sub_systems.fun_progressions.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.feature.sub_systems.fun_progressions.FunEventType — INHERITS → enum.IntEnum (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig._FunMetaProgressionConfig__packProgressionsConfigs (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig.defaults (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig — INHERITS → fun_random.helpers.server_settings._FunMetaProgressionConfig (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressionConfig — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressionConfig.defaults (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressionConfig — INHERITS → fun_random.helpers.server_settings._FunProgressionConfig (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__buildActiveProgression (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__buildProgression (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__invalidateProgressions (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__invokeProgressionEvent (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__onEventsSyncCompleted (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__onProgressionTick (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__onProgressionUpdate (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__onTokensUpdate (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__recalculateProgressionTimer (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.clear (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.getActiveProgression (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.getProgressionTimer (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.isProgressionExecutor (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.startProgressListening (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.stopProgressListening (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions — INHERITS → skeletons.gui.game_control.IFunProgressions (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.getAllBonuses (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.setResetTimestamp (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.updateCounter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.activeStage (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.conditions (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.config (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.hasUnlimitedProgression (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.isInUnlimitedProgression (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.isNotifiable (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.resetTimer (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.resetTimestamp (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.stages (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.state (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.statusTimer (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.unlimitedProgression (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.FunTimersShifts — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.clear (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getActionEntities (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getActions (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getActiveQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAffectedAction (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAllEvents (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAllQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getBattleQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getBoosterAction (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getCompensation (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getCurrentEvents (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getDailyQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getEconomicsAction (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getEvents (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getFutureEvents (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getGroups (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getHiddenQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getItemAction (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getMotiveQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getPersonalMissions (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getPremiumQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getProgressiveReward (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestByID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getRankedQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getRentAction (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.init (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.start (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.stop (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.update (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.dailyQuests (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.isStarted (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.prefetcher (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.questsProgress (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.waitForSync (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.init (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.onDisconnected (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.update (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.items (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.waitForSync (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.Notifiable — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.addNotificator (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.Notifiable — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.addNotificators (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.Notifiable — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.clearNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.Notifiable — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.startNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.Notifiable — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.stopNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.SharedEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.SimpleNotifier — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.TimerNotifier — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_progressions.TimerNotifier._getNextNotificationDelta (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.TimerNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- fun_random.gui.feature.sub_systems.fun_progressions — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_progressions — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_progressions — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:26Z | runtime_introspection | Read-only REPL inventory: 143 symbols and 137 relationships.
