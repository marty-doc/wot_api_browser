# fun_random.gui.battle_control runtime API

- Module: fun_random.gui.battle_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:08Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### fun_random.gui.battle_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "FunRandomHelpPagesBuilder", 
    "FunRandomTipsCriteria", 
    "absolute_import", 
    "arena_info", 
    "controllers", 
    "registerBattleTipCriteria", 
    "registerFunRandomBattle", 
    "registerIngameHelpPagesBuilder"
  ]
}

### fun_random.gui.battle_control.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.battle_control.FunRandomHelpPagesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "isExclusive", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.battle_control.FunRandomHelpPagesBuilder._collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.FunRandomHelpPagesBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "ctx", 
      "arenaVisitor", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/ingame_help/fun_random_pages.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_control.FunRandomHelpPagesBuilder.buildPages

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.FunRandomHelpPagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.battle_control.FunRandomHelpPagesBuilder.isExclusive

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.FunRandomHelpPagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/ingame_help/fun_random_pages.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_control.FunRandomHelpPagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.FunRandomHelpPagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/ingame_help/fun_random_pages.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_control.FunRandomTipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_FunRandomTipsCriteria__sessionProvider", 
    "_getTipsValidator", 
    "find"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.battle_control.FunRandomTipsCriteria._getTipsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.FunRandomTipsCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/tips.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_control.FunRandomTipsCriteria.find

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.FunRandomTipsCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.battle_control.registerBattleTipCriteria

- Kind: function
- Signature: (guiType, criteriaCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiType", 
      "criteriaCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_control.registerFunRandomBattle

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_control/__init__.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_control.registerIngameHelpPagesBuilder

- Kind: function
- Signature: (builder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "builder"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 670, 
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

- fun_random.gui.battle_control.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- fun_random.gui.battle_control.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.battle_control.FunRandomHelpPagesBuilder — DECLARES_METHOD → fun_random.gui.battle_control.FunRandomHelpPagesBuilder._collectHelpCtx (Runtime class dictionary)
- fun_random.gui.battle_control.FunRandomHelpPagesBuilder — DECLARES_METHOD → fun_random.gui.battle_control.FunRandomHelpPagesBuilder.buildPages (Runtime class dictionary)
- fun_random.gui.battle_control.FunRandomHelpPagesBuilder — DECLARES_METHOD → fun_random.gui.battle_control.FunRandomHelpPagesBuilder.isExclusive (Runtime class dictionary)
- fun_random.gui.battle_control.FunRandomHelpPagesBuilder — DECLARES_METHOD → fun_random.gui.battle_control.FunRandomHelpPagesBuilder.priority (Runtime class dictionary)
- fun_random.gui.battle_control.FunRandomHelpPagesBuilder — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.battle_control.FunRandomHelpPagesBuilder — INHERITS → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- fun_random.gui.battle_control.FunRandomTipsCriteria — DECLARES_METHOD → fun_random.gui.battle_control.FunRandomTipsCriteria._getTipsValidator (Runtime class dictionary)
- fun_random.gui.battle_control.FunRandomTipsCriteria — DECLARES_METHOD → fun_random.gui.battle_control.FunRandomTipsCriteria.find (Runtime class dictionary)
- fun_random.gui.battle_control.FunRandomTipsCriteria — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.battle_control.FunRandomTipsCriteria — INHERITS → helpers.tips.TipsCriteria (Runtime class __bases__)
- fun_random.gui.battle_control — IMPORTS → fun_random.gui.battle_control.arena_info (Runtime module namespace reference)
- fun_random.gui.battle_control — IMPORTS → fun_random.gui.battle_control.controllers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:08Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 14 relationships.
