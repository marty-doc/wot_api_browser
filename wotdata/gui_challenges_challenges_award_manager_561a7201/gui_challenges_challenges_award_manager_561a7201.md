# gui.challenges.challenges_award_manager runtime API

- Module: gui.challenges.challenges_award_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:36Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### gui.challenges.challenges_award_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AwardsManager", 
    "BonusesLayout", 
    "TYPE_CHECKING", 
    "_CONFIG_FILENAME", 
    "absolute_import", 
    "awardsFactory", 
    "getNonQuestBonuses", 
    "mergeBonuses", 
    "splitBonuses", 
    "viewitems"
  ]
}

### gui.challenges.challenges_award_manager.AwardsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_AwardsManager__bonusesLayout", 
    "composeBonuses", 
    "composeVisibleBonuses", 
    "finalize", 
    "hideInvisible", 
    "init", 
    "sortBonuses", 
    "sortMergeBonuses", 
    "sortVisibleBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.challenges.challenges_award_manager.AwardsManager.composeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_award_manager.AwardsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "rewards", 
      "ctx", 
      "reverse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.AwardsManager.composeVisibleBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_award_manager.AwardsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "rewards", 
      "ctx", 
      "reverse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.AwardsManager.finalize

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_award_manager.AwardsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.AwardsManager.hideInvisible

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_award_manager.AwardsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.AwardsManager.init

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_award_manager.AwardsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.AwardsManager.sortBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_award_manager.AwardsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonuses", 
      "reverse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.AwardsManager.sortMergeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_award_manager.AwardsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonuses", 
      "reverse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.AwardsManager.sortVisibleBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_award_manager.AwardsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonuses", 
      "reverse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.BonusesLayout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BonusesLayout__getParameter", 
    "_BonusesLayout__loadLayout", 
    "_parseOverride", 
    "_parseSectionValues", 
    "_parseSections", 
    "fini", 
    "getIsVisible", 
    "getPriority", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.challenges.challenges_award_manager.BonusesLayout._BonusesLayout__getParameter

- Kind: method
- Signature: (self, parameterType, default, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_award_manager.BonusesLayout", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "parameterType", 
      "default", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.BonusesLayout._BonusesLayout__loadLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_award_manager.BonusesLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.BonusesLayout._parseOverride

- Kind: method
- Signature: (self, storage, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_award_manager.BonusesLayout", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "storage", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.BonusesLayout._parseSectionValues

- Kind: method
- Signature: (self, storage, name, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_award_manager.BonusesLayout", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "storage", 
      "name", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.BonusesLayout._parseSections

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_award_manager.BonusesLayout", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.BonusesLayout.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_award_manager.BonusesLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.BonusesLayout.getIsVisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_award_manager.BonusesLayout", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.BonusesLayout.getPriority

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_award_manager.BonusesLayout", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.BonusesLayout.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_award_manager.BonusesLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.challenges.challenges_award_manager._CONFIG_FILENAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.challenges.challenges_award_manager.awardsFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "value", 
      "bonusesDict", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.mergeBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 4012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.splitBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 4184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_award_manager.viewitems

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

- gui.challenges.challenges_award_manager.AwardsManager — DECLARES_METHOD → gui.challenges.challenges_award_manager.AwardsManager.composeBonuses (Runtime class dictionary)
- gui.challenges.challenges_award_manager.AwardsManager — DECLARES_METHOD → gui.challenges.challenges_award_manager.AwardsManager.composeVisibleBonuses (Runtime class dictionary)
- gui.challenges.challenges_award_manager.AwardsManager — DECLARES_METHOD → gui.challenges.challenges_award_manager.AwardsManager.finalize (Runtime class dictionary)
- gui.challenges.challenges_award_manager.AwardsManager — DECLARES_METHOD → gui.challenges.challenges_award_manager.AwardsManager.hideInvisible (Runtime class dictionary)
- gui.challenges.challenges_award_manager.AwardsManager — DECLARES_METHOD → gui.challenges.challenges_award_manager.AwardsManager.init (Runtime class dictionary)
- gui.challenges.challenges_award_manager.AwardsManager — DECLARES_METHOD → gui.challenges.challenges_award_manager.AwardsManager.sortBonuses (Runtime class dictionary)
- gui.challenges.challenges_award_manager.AwardsManager — DECLARES_METHOD → gui.challenges.challenges_award_manager.AwardsManager.sortMergeBonuses (Runtime class dictionary)
- gui.challenges.challenges_award_manager.AwardsManager — DECLARES_METHOD → gui.challenges.challenges_award_manager.AwardsManager.sortVisibleBonuses (Runtime class dictionary)
- gui.challenges.challenges_award_manager.AwardsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.challenges.challenges_award_manager.BonusesLayout — DECLARES_METHOD → gui.challenges.challenges_award_manager.BonusesLayout._BonusesLayout__getParameter (Runtime class dictionary)
- gui.challenges.challenges_award_manager.BonusesLayout — DECLARES_METHOD → gui.challenges.challenges_award_manager.BonusesLayout._BonusesLayout__loadLayout (Runtime class dictionary)
- gui.challenges.challenges_award_manager.BonusesLayout — DECLARES_METHOD → gui.challenges.challenges_award_manager.BonusesLayout._parseOverride (Runtime class dictionary)
- gui.challenges.challenges_award_manager.BonusesLayout — DECLARES_METHOD → gui.challenges.challenges_award_manager.BonusesLayout._parseSectionValues (Runtime class dictionary)
- gui.challenges.challenges_award_manager.BonusesLayout — DECLARES_METHOD → gui.challenges.challenges_award_manager.BonusesLayout._parseSections (Runtime class dictionary)
- gui.challenges.challenges_award_manager.BonusesLayout — DECLARES_METHOD → gui.challenges.challenges_award_manager.BonusesLayout.fini (Runtime class dictionary)
- gui.challenges.challenges_award_manager.BonusesLayout — DECLARES_METHOD → gui.challenges.challenges_award_manager.BonusesLayout.getIsVisible (Runtime class dictionary)
- gui.challenges.challenges_award_manager.BonusesLayout — DECLARES_METHOD → gui.challenges.challenges_award_manager.BonusesLayout.getPriority (Runtime class dictionary)
- gui.challenges.challenges_award_manager.BonusesLayout — DECLARES_METHOD → gui.challenges.challenges_award_manager.BonusesLayout.init (Runtime class dictionary)
- gui.challenges.challenges_award_manager.BonusesLayout — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:36Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 19 relationships.
