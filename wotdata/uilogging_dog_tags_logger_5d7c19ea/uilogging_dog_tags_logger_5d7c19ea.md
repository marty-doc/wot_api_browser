# uilogging.dog_tags.logger runtime API

- Module: uilogging.dog_tags.logger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:58Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### uilogging.dog_tags.logger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AnimatedDogTagsViewLogger", 
    "DogTagAchievementStates", 
    "DogTagActions", 
    "DogTagsMetricsLoger", 
    "DogTagsTooltipLogger", 
    "DogTagsViewKeys", 
    "DogTagsViewLogger", 
    "FEATURE", 
    "MIN_VIEW_TIME", 
    "MetricsLogger", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "getAchievementByID", 
    "noexcept"
  ]
}

### uilogging.dog_tags.logger.AnimatedDogTagsViewLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_AnimatedDogTagsViewLogger__getStateInfo", 
    "_parentScreen", 
    "logClick", 
    "logClickAchievement", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.dog_tags.logger.DogTagsMetricsLoger"
  ]
}

### uilogging.dog_tags.logger.AnimatedDogTagsViewLogger._AnimatedDogTagsViewLogger__getStateInfo

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.dog_tags.logger.AnimatedDogTagsViewLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/dog_tags/logger.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.dog_tags.logger.AnimatedDogTagsViewLogger.logClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.dog_tags.logger.AnimatedDogTagsViewLogger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "parentScreen", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/dog_tags/logger.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.dog_tags.logger.AnimatedDogTagsViewLogger.logClickAchievement

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.dog_tags.logger.AnimatedDogTagsViewLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.dog_tags.logger.AnimatedDogTagsViewLogger.onViewOpen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.dog_tags.logger.AnimatedDogTagsViewLogger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "parentScreen", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/dog_tags/logger.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.dog_tags.logger.DogTagAchievementStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMPLETED", 
    "IN_PROGRESS", 
    "NO_PROGRESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.dog_tags.logger.DogTagActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLICK", 
    "DISPLAY", 
    "VIEWED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.dog_tags.logger.DogTagsMetricsLoger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "logClick", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.dog_tags.logger.DogTagsMetricsLoger.logClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.dog_tags.logger.DogTagsMetricsLoger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.dog_tags.logger.DogTagsMetricsLoger.onViewOpen

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.dog_tags.logger.DogTagsMetricsLoger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.dog_tags.logger.DogTagsTooltipLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_currentViewKey", 
    "_parentViewKey", 
    "reset", 
    "viewClosed", 
    "viewOpened"
  ], 
  "bases": [
    "uilogging.dog_tags.logger.DogTagsMetricsLoger"
  ]
}

### uilogging.dog_tags.logger.DogTagsTooltipLogger.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.dog_tags.logger.DogTagsTooltipLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/dog_tags/logger.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.dog_tags.logger.DogTagsTooltipLogger.viewClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.dog_tags.logger.DogTagsTooltipLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/uilogging/dog_tags/logger.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.dog_tags.logger.DogTagsTooltipLogger.viewOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.dog_tags.logger.DogTagsTooltipLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/dog_tags/logger.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.dog_tags.logger.DogTagsViewKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCOUNT_DASHBOARD", 
    "ANIMATED_DOG_TAG", 
    "DOG_TAG", 
    "HANGAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.dog_tags.logger.DogTagsViewLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_parentScreen", 
    "logClick", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.dog_tags.logger.DogTagsMetricsLoger"
  ]
}

### uilogging.dog_tags.logger.DogTagsViewLogger.logClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.dog_tags.logger.DogTagsViewLogger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "parentScreen", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/dog_tags/logger.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.dog_tags.logger.DogTagsViewLogger.onViewOpen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.dog_tags.logger.DogTagsViewLogger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "parentScreen", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/dog_tags/logger.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.dog_tags.logger.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.dog_tags.logger.MIN_VIEW_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### uilogging.dog_tags.logger.MetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### uilogging.dog_tags.logger.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.dog_tags.logger.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.dog_tags.logger.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.dog_tags.logger.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.dog_tags.logger.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.dog_tags.logger.MetricsLogger", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel", 
      "timeLimit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20", 
      "0.0"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.dog_tags.logger.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### uilogging.dog_tags.logger.getAchievementByID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "achievementID", 
      "achievementCategory", 
      "dossierDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.dog_tags.logger.noexcept

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- uilogging.dog_tags.logger.AnimatedDogTagsViewLogger — DECLARES_METHOD → uilogging.dog_tags.logger.AnimatedDogTagsViewLogger._AnimatedDogTagsViewLogger__getStateInfo (Runtime class dictionary)
- uilogging.dog_tags.logger.AnimatedDogTagsViewLogger — DECLARES_METHOD → uilogging.dog_tags.logger.AnimatedDogTagsViewLogger.logClick (Runtime class dictionary)
- uilogging.dog_tags.logger.AnimatedDogTagsViewLogger — DECLARES_METHOD → uilogging.dog_tags.logger.AnimatedDogTagsViewLogger.logClickAchievement (Runtime class dictionary)
- uilogging.dog_tags.logger.AnimatedDogTagsViewLogger — DECLARES_METHOD → uilogging.dog_tags.logger.AnimatedDogTagsViewLogger.onViewOpen (Runtime class dictionary)
- uilogging.dog_tags.logger.AnimatedDogTagsViewLogger — INHERITS → uilogging.dog_tags.logger.DogTagsMetricsLoger (Runtime class __bases__)
- uilogging.dog_tags.logger.DogTagAchievementStates — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.dog_tags.logger.DogTagActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.dog_tags.logger.DogTagsMetricsLoger — DECLARES_METHOD → uilogging.dog_tags.logger.DogTagsMetricsLoger.logClick (Runtime class dictionary)
- uilogging.dog_tags.logger.DogTagsMetricsLoger — DECLARES_METHOD → uilogging.dog_tags.logger.DogTagsMetricsLoger.onViewOpen (Runtime class dictionary)
- uilogging.dog_tags.logger.DogTagsMetricsLoger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.dog_tags.logger.DogTagsTooltipLogger — DECLARES_METHOD → uilogging.dog_tags.logger.DogTagsTooltipLogger.reset (Runtime class dictionary)
- uilogging.dog_tags.logger.DogTagsTooltipLogger — DECLARES_METHOD → uilogging.dog_tags.logger.DogTagsTooltipLogger.viewClosed (Runtime class dictionary)
- uilogging.dog_tags.logger.DogTagsTooltipLogger — DECLARES_METHOD → uilogging.dog_tags.logger.DogTagsTooltipLogger.viewOpened (Runtime class dictionary)
- uilogging.dog_tags.logger.DogTagsTooltipLogger — INHERITS → uilogging.dog_tags.logger.DogTagsMetricsLoger (Runtime class __bases__)
- uilogging.dog_tags.logger.DogTagsViewKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.dog_tags.logger.DogTagsViewLogger — DECLARES_METHOD → uilogging.dog_tags.logger.DogTagsViewLogger.logClick (Runtime class dictionary)
- uilogging.dog_tags.logger.DogTagsViewLogger — DECLARES_METHOD → uilogging.dog_tags.logger.DogTagsViewLogger.onViewOpen (Runtime class dictionary)
- uilogging.dog_tags.logger.DogTagsViewLogger — INHERITS → uilogging.dog_tags.logger.DogTagsMetricsLoger (Runtime class __bases__)
- uilogging.dog_tags.logger.MetricsLogger — DECLARES_METHOD → uilogging.dog_tags.logger.MetricsLogger.log (Runtime class dictionary)
- uilogging.dog_tags.logger.MetricsLogger — DECLARES_METHOD → uilogging.dog_tags.logger.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.dog_tags.logger.MetricsLogger — DECLARES_METHOD → uilogging.dog_tags.logger.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.dog_tags.logger.MetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:58Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 22 relationships.
