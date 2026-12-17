# fun_random.gui.ingame_help.fun_random_pages runtime API

- Module: fun_random.gui.ingame_help.fun_random_pages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:04Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### fun_random.gui.ingame_help.fun_random_pages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "DetailedHelpPagesBuilder", 
    "FunRandomHelpPagesBuilder", 
    "FunSubModesWatcher", 
    "HelpHintContext", 
    "HelpPagePriority", 
    "absolute_import", 
    "addPage", 
    "backport", 
    "hasBattleSubMode", 
    "text_styles"
  ]
}

### fun_random.gui.ingame_help.fun_random_pages.ARENA_GUI_TYPE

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

### fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_buildKey", 
    "_collectHelpCtx", 
    "buildPages", 
    "collectHelpCtx", 
    "isExclusive", 
    "isSuitableForCtx", 
    "priority"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder._buildKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "virtualKey", 
      "keyName", 
      "isLong"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder._collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder", 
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
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.buildPages

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder", 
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
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.isExclusive

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.isSuitableForCtx

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder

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

### fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder._collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder.buildPages

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder.isExclusive

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher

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

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher", 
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

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher", 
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

### fun_random.gui.ingame_help.fun_random_pages.HelpHintContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "FUN_RANDOM"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HelpHintContext"
  ]
}

### fun_random.gui.ingame_help.fun_random_pages.HelpPagePriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "FUN_RANDOM"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.HelpPagePriority"
  ]
}

### fun_random.gui.ingame_help.fun_random_pages.addPage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "datailedList", 
      "headerTitle", 
      "title", 
      "descr", 
      "keys", 
      "image", 
      "roleImage", 
      "roleActions", 
      "hintCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/ingame_help/detailed_help_pages.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.ingame_help.fun_random_pages.hasBattleSubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 53, 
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

- fun_random.gui.ingame_help.fun_random_pages.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- fun_random.gui.ingame_help.fun_random_pages.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder._buildKey (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder._collectHelpCtx (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.buildPages (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.collectHelpCtx (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.isExclusive (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.isSuitableForCtx (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.priority (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder._collectHelpCtx (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder.buildPages (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder.isExclusive (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder.priority (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder — INHERITS → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.ingame_help.fun_random_pages.HelpHintContext — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HelpHintContext (Runtime class __bases__)
- fun_random.gui.ingame_help.fun_random_pages.HelpPagePriority — INHERITS → gui.ingame_help.detailed_help_pages.HelpPagePriority (Runtime class __bases__)
- fun_random.gui.ingame_help.fun_random_pages — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.ingame_help.fun_random_pages — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:04Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 36 relationships.
