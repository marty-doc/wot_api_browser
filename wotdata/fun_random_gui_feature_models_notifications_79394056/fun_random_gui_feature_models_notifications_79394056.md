# fun_random.gui.feature.models.notifications runtime API

- Module: fun_random.gui.feature.models.notifications
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:22Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.models.notifications

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "FUN_RANDOM_NOTIFICATIONS_FROZEN", 
    "FUN_RANDOM_NOTIFICATIONS_PROGRESSIONS", 
    "FUN_RANDOM_NOTIFICATIONS_SUB_MODES", 
    "FunNewProgressionNotification", 
    "FunNewSubModesNotification", 
    "FunNotification", 
    "FunNotificationCtx", 
    "FunNotificationSubModeState", 
    "FunNotificationType", 
    "FunStopSubModesNotification", 
    "FunSwitchOffSubModesNotification", 
    "FunSwitchOnSubModesNotification", 
    "ReprInjector", 
    "absolute_import", 
    "typing", 
    "viewvalues"
  ]
}

### fun_random.gui.feature.models.notifications.FUN_RANDOM_NOTIFICATIONS_FROZEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.models.notifications.FUN_RANDOM_NOTIFICATIONS_PROGRESSIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.models.notifications.FUN_RANDOM_NOTIFICATIONS_SUB_MODES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.models.notifications.FunNewProgressionNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildNotifications"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

### fun_random.gui.feature.models.notifications.FunNewProgressionNotification.buildNotifications

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNewProgressionNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/notifications.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.notifications.FunNewSubModesNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_NEW_NOTIFICATION", 
    "_NEW_STATES", 
    "_PROGRESSION_NOTIFICATION", 
    "aggregateNotifications", 
    "buildNotifications", 
    "isNewProgression", 
    "subModesIDs"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

### fun_random.gui.feature.models.notifications.FunNewSubModesNotification.aggregateNotifications

- Kind: method
- Signature: (cls, notifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNewSubModesNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "notifications"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/notifications.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.notifications.FunNewSubModesNotification.buildNotifications

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNewSubModesNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/notifications.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.notifications.FunNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getSettingsKeys", 
    "_isNewProgression", 
    "_markProgressionAsSeen", 
    "aggregateNotifications", 
    "buildNotifications", 
    "notificationType", 
    "updateStoredSubModes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.models.notifications.FunNotification._getSettingsKeys

- Kind: method
- Signature: (cls, subModes, subModesIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNotification", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "subModes", 
      "subModesIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/notifications.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.notifications.FunNotification._isNewProgression

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/notifications.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.notifications.FunNotification._markProgressionAsSeen

- Kind: method
- Signature: (cls, progression, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNotification", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "progression", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/notifications.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.notifications.FunNotification.aggregateNotifications

- Kind: method
- Signature: (cls, notifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "notifications"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/notifications.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.notifications.FunNotification.buildNotifications

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/notifications.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.notifications.FunNotification.updateStoredSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNotification", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "subModes", 
      "subModesIDs", 
      "settings", 
      "isRemove", 
      "isFrozen"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/notifications.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.notifications.FunNotificationCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isInFunRandom", 
    "newStates", 
    "progression", 
    "settings", 
    "subModes", 
    "transactions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.models.notifications.FunNotificationSubModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AFTER_SEASON", 
    "AVAILABLE", 
    "BEFORE_SEASON", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fun_random.gui.feature.models.notifications.FunNotificationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "NEW_PROGRESSION", 
    "NEW_SUB_MODES", 
    "STOP_ALL_SUB_MODES", 
    "STOP_SUB_MODES", 
    "SWITCH_OFF_SUB_MODES", 
    "SWITCH_ON_SUB_MODES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.models.notifications.FunStopSubModesNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_FINISH_STATES", 
    "_PROGRESSION_NOTIFICATION", 
    "_STOP_NOTIFICATIONS", 
    "aggregateNotifications", 
    "buildNotifications", 
    "isNewProgression", 
    "subModesIDs"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

### fun_random.gui.feature.models.notifications.FunStopSubModesNotification.aggregateNotifications

- Kind: method
- Signature: (cls, notifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.notifications.FunStopSubModesNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "notifications"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/notifications.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.notifications.FunStopSubModesNotification.buildNotifications

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.notifications.FunStopSubModesNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/notifications.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.notifications.FunSwitchOffSubModesNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_AVAILABLE_STATE", 
    "_FROZEN_STATE", 
    "buildNotifications", 
    "subModesIDs"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

### fun_random.gui.feature.models.notifications.FunSwitchOffSubModesNotification.buildNotifications

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.notifications.FunSwitchOffSubModesNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/notifications.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.notifications.FunSwitchOnSubModesNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_AVAILABLE_STATE", 
    "buildNotifications", 
    "subModesIDs"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

### fun_random.gui.feature.models.notifications.FunSwitchOnSubModesNotification.buildNotifications

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.notifications.FunSwitchOnSubModesNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/notifications.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.notifications.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.models.notifications.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.notifications.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.notifications.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.notifications.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.notifications.viewvalues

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
    "first_line": 296, 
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

- fun_random.gui.feature.models.notifications.FunNewProgressionNotification — DECLARES_METHOD → fun_random.gui.feature.models.notifications.FunNewProgressionNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNewProgressionNotification — INHERITS → fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.FunNewSubModesNotification — DECLARES_METHOD → fun_random.gui.feature.models.notifications.FunNewSubModesNotification.aggregateNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNewSubModesNotification — DECLARES_METHOD → fun_random.gui.feature.models.notifications.FunNewSubModesNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNewSubModesNotification — INHERITS → fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.FunNotificationCtx — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.FunNotificationSubModeState — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.FunNotificationType — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.FunNotification — DECLARES_METHOD → fun_random.gui.feature.models.notifications.FunNotification._getSettingsKeys (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNotification — DECLARES_METHOD → fun_random.gui.feature.models.notifications.FunNotification._isNewProgression (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNotification — DECLARES_METHOD → fun_random.gui.feature.models.notifications.FunNotification._markProgressionAsSeen (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNotification — DECLARES_METHOD → fun_random.gui.feature.models.notifications.FunNotification.aggregateNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNotification — DECLARES_METHOD → fun_random.gui.feature.models.notifications.FunNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNotification — DECLARES_METHOD → fun_random.gui.feature.models.notifications.FunNotification.updateStoredSubModes (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNotification — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.FunStopSubModesNotification — DECLARES_METHOD → fun_random.gui.feature.models.notifications.FunStopSubModesNotification.aggregateNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunStopSubModesNotification — DECLARES_METHOD → fun_random.gui.feature.models.notifications.FunStopSubModesNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunStopSubModesNotification — INHERITS → fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.FunSwitchOffSubModesNotification — DECLARES_METHOD → fun_random.gui.feature.models.notifications.FunSwitchOffSubModesNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunSwitchOffSubModesNotification — INHERITS → fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.FunSwitchOnSubModesNotification — DECLARES_METHOD → fun_random.gui.feature.models.notifications.FunSwitchOnSubModesNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunSwitchOnSubModesNotification — INHERITS → fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.ReprInjector — DECLARES_METHOD → fun_random.gui.feature.models.notifications.ReprInjector.simple (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.ReprInjector — DECLARES_METHOD → fun_random.gui.feature.models.notifications.ReprInjector.withParent (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.notifications — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:22Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 26 relationships.
