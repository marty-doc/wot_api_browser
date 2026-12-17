# fun_random.gui.shared.fun_system_factory runtime API

- Module: fun_random.gui.shared.fun_system_factory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:19Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### fun_random.gui.shared.fun_system_factory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CollectEventsManager", 
    "FunFactoryConstants", 
    "absolute_import", 
    "collectBattleResultsMessageSubFormatter", 
    "collectBattleResultsSoundEnv", 
    "collectBattleResultsSubPresenters", 
    "collectFunRandomSubMode", 
    "collectModeAssetsPackConfigPath", 
    "registerBattleResultsMessageSubFormatter", 
    "registerBattleResultsSoundEnv", 
    "registerBattleResultsSubPresenter", 
    "registerFunRandomSubMode", 
    "registerModeAssetsPackConfigPath"
  ]
}

### fun_random.gui.shared.fun_system_factory.CollectEventsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addListener", 
    "handleEvent", 
    "handlers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.shared.fun_system_factory.CollectEventsManager.addListener

- Kind: method
- Signature: (self, eventID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.fun_system_factory.CollectEventsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.fun_system_factory.CollectEventsManager.handleEvent

- Kind: method
- Signature: (self, eventID, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.fun_system_factory.CollectEventsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventID", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.fun_system_factory.CollectEventsManager.handlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.shared.fun_system_factory.CollectEventsManager"
}

### fun_random.gui.shared.fun_system_factory.FunFactoryConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BATTLE_RESULTS_SOUND_ENV", 
    "BATTLE_RESULTS_SUB_FORMATTER", 
    "BATTLE_RESULTS_SUB_PRESENTER", 
    "MODE_ASSETS_PACK_CONFIG_PATH", 
    "SUB_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.shared.fun_system_factory.collectBattleResultsMessageSubFormatter

- Kind: function
- Signature: (arenaGuiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/shared/fun_system_factory.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.fun_system_factory.collectBattleResultsSoundEnv

- Kind: function
- Signature: (arenaGuiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/shared/fun_system_factory.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.fun_system_factory.collectBattleResultsSubPresenters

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
    "filename": "fun_random/scripts/client/fun_random/gui/shared/fun_system_factory.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.fun_system_factory.collectFunRandomSubMode

- Kind: function
- Signature: (subModeImpl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModeImpl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/shared/fun_system_factory.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.fun_system_factory.collectModeAssetsPackConfigPath

- Kind: function
- Signature: (assetsPointer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "assetsPointer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/shared/fun_system_factory.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.fun_system_factory.registerBattleResultsMessageSubFormatter

- Kind: function
- Signature: (arenaGuiType, battleResultsFormatterCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "arenaGuiType", 
      "battleResultsFormatterCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/shared/fun_system_factory.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.fun_system_factory.registerBattleResultsSoundEnv

- Kind: function
- Signature: (arenaGuiType, battleResultsSoundEnvCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "arenaGuiType", 
      "battleResultsSoundEnvCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/shared/fun_system_factory.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.fun_system_factory.registerBattleResultsSubPresenter

- Kind: function
- Signature: (subModeImpl, subPresenterCls, viewCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "subModeImpl", 
      "subPresenterCls", 
      "viewCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/shared/fun_system_factory.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.fun_system_factory.registerFunRandomSubMode

- Kind: function
- Signature: (subModeImpl, subMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "subModeImpl", 
      "subMode"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/shared/fun_system_factory.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.shared.fun_system_factory.registerModeAssetsPackConfigPath

- Kind: function
- Signature: (assetsPointer, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "assetsPointer", 
      "path"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/shared/fun_system_factory.py", 
    "first_line": 69, 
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

- fun_random.gui.shared.fun_system_factory.CollectEventsManager — DECLARES_METHOD → fun_random.gui.shared.fun_system_factory.CollectEventsManager.addListener (Runtime class dictionary)
- fun_random.gui.shared.fun_system_factory.CollectEventsManager — DECLARES_METHOD → fun_random.gui.shared.fun_system_factory.CollectEventsManager.handleEvent (Runtime class dictionary)
- fun_random.gui.shared.fun_system_factory.CollectEventsManager — DECLARES_PROPERTY → fun_random.gui.shared.fun_system_factory.CollectEventsManager.handlers (Runtime property descriptor)
- fun_random.gui.shared.fun_system_factory.CollectEventsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.shared.fun_system_factory.FunFactoryConstants — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:19Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 5 relationships.
