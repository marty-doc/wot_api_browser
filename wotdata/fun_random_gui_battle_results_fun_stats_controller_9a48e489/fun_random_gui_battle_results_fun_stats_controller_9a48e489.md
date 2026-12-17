# fun_random.gui.battle_results.fun_stats_controller runtime API

- Module: fun_random.gui.battle_results.fun_stats_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:11Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### fun_random.gui.battle_results.fun_stats_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BattleResults", 
    "FunBattleResultStatsCtrl", 
    "FunSubModesWatcher", 
    "IBattleResultStatsCtrl", 
    "SoftException", 
    "absolute_import", 
    "getEventID", 
    "pushNoBattleResultsDataMessage", 
    "showFunRandomBattleResults", 
    "typing"
  ]
}

### fun_random.gui.battle_results.fun_stats_controller.BattleResults

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BattleResults(results, reusable)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "results", 
    "reusable"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### fun_random.gui.battle_results.fun_stats_controller.BattleResults._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.BattleResults", 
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

### fun_random.gui.battle_results.fun_stats_controller.BattleResults._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BattleResults object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.BattleResults", 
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

### fun_random.gui.battle_results.fun_stats_controller.BattleResults._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BattleResults object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.BattleResults", 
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

### fun_random.gui.battle_results.fun_stats_controller.BattleResults.results

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.BattleResults"
}

### fun_random.gui.battle_results.fun_stats_controller.BattleResults.reusable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.BattleResults"
}

### fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "ctrlImplType", 
    "getResults", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/fun_stats_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.ctrlImplType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl"
}

### fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/fun_stats_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/fun_stats_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/fun_stats_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/fun_stats_controller.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "results", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/fun_stats_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "subModesIDs", 
      "isOrdered"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "subModesWatcher", 
      "subModeID"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CTRL_IMPL_TYPE_FLASH", 
    "CTRL_IMPL_TYPE_GAMEFACE", 
    "clear", 
    "ctrlImplType", 
    "getResults", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "representativeArenaBonusType", 
    "setResults"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/stats_ctrl.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.ctrlImplType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl"
}

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/stats_ctrl.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/stats_ctrl.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/stats_ctrl.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaUniqueID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/stats_ctrl.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.representativeArenaBonusType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/stats_ctrl.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "results", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/stats_ctrl.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### fun_random.gui.battle_results.fun_stats_controller.getEventID

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/pbs_helpers.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.pushNoBattleResultsDataMessage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/common.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.fun_stats_controller.showFunRandomBattleResults

- Kind: function
- Signature: (arenaUniqueID, subModeImpl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "arenaUniqueID", 
      "subModeImpl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/shared/event_dispatcher.py", 
    "first_line": 28, 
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

- fun_random.gui.battle_results.fun_stats_controller.BattleResults — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.BattleResults._asdict (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.BattleResults — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.BattleResults._make (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.BattleResults — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.BattleResults._replace (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.BattleResults — DECLARES_PROPERTY → fun_random.gui.battle_results.fun_stats_controller.BattleResults.results (Runtime property descriptor)
- fun_random.gui.battle_results.fun_stats_controller.BattleResults — DECLARES_PROPERTY → fun_random.gui.battle_results.fun_stats_controller.BattleResults.reusable (Runtime property descriptor)
- fun_random.gui.battle_results.fun_stats_controller.BattleResults — INHERITS → __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.clear (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.getResults (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.getVO (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.setResults (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl — DECLARES_PROPERTY → fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl — INHERITS → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.clear (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.getResults (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.getVO (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.setResults (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl — DECLARES_PROPERTY → fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.fun_stats_controller.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- fun_random.gui.battle_results.fun_stats_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:11Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 42 relationships.
