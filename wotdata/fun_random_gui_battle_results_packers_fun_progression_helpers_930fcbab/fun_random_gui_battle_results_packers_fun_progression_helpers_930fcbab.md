# fun_random.gui.battle_results.packers.fun_progression_helpers runtime API

- Module: fun_random.gui.battle_results.packers.fun_progression_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:12Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### fun_random.gui.battle_results.packers.fun_progression_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "FEP_PROGRESSION_ALT_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_BASE_TEMPLATE", 
    "FEP_PROGRESSION_COUNTER_ID", 
    "FEP_PROGRESSION_EXECUTOR_QUEST_ID", 
    "FEP_PROGRESSION_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_UNLIMITED_ALT_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_UNLIMITED_COUNTER_ID", 
    "FEP_PROGRESSION_UNLIMITED_EXECUTOR_QUEST_ID", 
    "FEP_PROGRESSION_UNLIMITED_TRIGGER_QUEST_ID", 
    "FunPbsProgressionHelper", 
    "FunPbsUnlimitedProgressionHelper", 
    "_PbsProgress", 
    "_PostbattleProgressionHelper", 
    "_START_STAGE", 
    "absolute_import", 
    "findFirst", 
    "first", 
    "listvalues", 
    "math_utils", 
    "namedtuple", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_ALT_TRIGGER_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_BASE_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_COUNTER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_EXECUTOR_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_TRIGGER_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_UNLIMITED_ALT_TRIGGER_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_UNLIMITED_COUNTER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_UNLIMITED_EXECUTOR_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_UNLIMITED_TRIGGER_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ALT_TRIGGER_QUEST_ID", 
    "_COUNTER_ID", 
    "_EXECUTOR_QUEST_ID", 
    "_FunPbsProgressionHelper__getActiveQuests", 
    "_TRIGGER_QUEST_ID", 
    "_collectProgressionData", 
    "_getBonuses"
  ], 
  "bases": [
    "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper"
  ]
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper._FunPbsProgressionHelper__getActiveQuests

- Kind: method
- Signature: (self, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "triggers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_progression_helpers.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper._collectProgressionData

- Kind: method
- Signature: (self, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progression"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_progression_helpers.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper._getBonuses

- Kind: method
- Signature: (self, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progression"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_progression_helpers.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ALT_TRIGGER_QUEST_ID", 
    "_COUNTER_ID", 
    "_EXECUTOR_QUEST_ID", 
    "_TRIGGER_QUEST_ID", 
    "_collectProgressionData", 
    "_getBonuses"
  ], 
  "bases": [
    "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper"
  ]
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper._collectProgressionData

- Kind: method
- Signature: (self, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progression"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_progression_helpers.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper._getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "progression", 
      "diffStage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_progression_helpers.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_PbsProgress(description, isUnlimitedProgression, bonuses, previousStage, currentStage, maximumStage, previousPoints, currentPoints, maximumPoints, earnedPoints, stageRequiredCounters)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonuses", 
    "currentPoints", 
    "currentStage", 
    "description", 
    "earnedPoints", 
    "isUnlimitedProgression", 
    "maximumPoints", 
    "maximumStage", 
    "previousPoints", 
    "previousStage", 
    "stageRequiredCounters"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _PbsProgress object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _PbsProgress object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.currentPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.currentStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.earnedPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.isUnlimitedProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.maximumPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.maximumStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.previousPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.previousStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.stageRequiredCounters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ALT_TRIGGER_QUEST_ID", 
    "_COUNTER_ID", 
    "_EXECUTOR_QUEST_ID", 
    "_PostbattleProgressionHelper__parseProgress", 
    "_TRIGGER_QUEST_ID", 
    "_altTriggers", 
    "_collectProgressionData", 
    "_countersProgress", 
    "_executors", 
    "_getBonuses", 
    "_getPoints", 
    "_hasProgress", 
    "_triggers", 
    "getProgressionData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._PostbattleProgressionHelper__parseProgress

- Kind: method
- Signature: (self, progression, questsProgress, questsTokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "progression", 
      "questsProgress", 
      "questsTokens"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_progression_helpers.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._collectProgressionData

- Kind: method
- Signature: (self, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progression"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_progression_helpers.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "progression", 
      "diffStage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_progression_helpers.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_progression_helpers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._hasProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_progression_helpers.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper.getProgressionData

- Kind: method
- Signature: (self, progression, questsProgress, questsTokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "progression", 
      "questsProgress", 
      "questsTokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_progression_helpers.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_progression_helpers._START_STAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.first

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

### fun_random.gui.battle_results.packers.fun_progression_helpers.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.packers.fun_progression_helpers.viewitems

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

### fun_random.gui.battle_results.packers.fun_progression_helpers.viewvalues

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

- fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper._FunPbsProgressionHelper__getActiveQuests (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper._collectProgressionData (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper._getBonuses (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper — INHERITS → fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper._collectProgressionData (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper._getBonuses (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper — INHERITS → fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress._asdict (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress._make (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress._replace (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress — DECLARES_PROPERTY → fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.bonuses (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress — DECLARES_PROPERTY → fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.currentPoints (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress — DECLARES_PROPERTY → fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.currentStage (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress — DECLARES_PROPERTY → fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.description (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress — DECLARES_PROPERTY → fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.earnedPoints (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress — DECLARES_PROPERTY → fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.isUnlimitedProgression (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress — DECLARES_PROPERTY → fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.maximumPoints (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress — DECLARES_PROPERTY → fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.maximumStage (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress — DECLARES_PROPERTY → fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.previousPoints (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress — DECLARES_PROPERTY → fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.previousStage (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress — DECLARES_PROPERTY → fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.stageRequiredCounters (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress — INHERITS → __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._PostbattleProgressionHelper__parseProgress (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._collectProgressionData (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._getBonuses (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._getPoints (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._hasProgress (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper.getProgressionData (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_progression_helpers — IMPORTS → math_utils (Runtime module namespace reference)
- fun_random.gui.battle_results.packers.fun_progression_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:12Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 31 relationships.
