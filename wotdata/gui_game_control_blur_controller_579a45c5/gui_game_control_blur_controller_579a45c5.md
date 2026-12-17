# gui.game_control.blur_controller runtime API

- Module: gui.game_control.blur_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:20Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.game_control.blur_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BlurController", 
    "BlurEffect", 
    "BlurManager", 
    "IBlurController", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "readBlurSettings"
  ]
}

### gui.game_control.blur_controller.BlurController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "createBlur", 
    "fini", 
    "getSettingsByAlias", 
    "init", 
    "onAccountBecomeNonPlayer"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBlurController"
  ]
}

### gui.game_control.blur_controller.BlurController.createBlur

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/blur_controller.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.BlurController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/blur_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.BlurController.getSettingsByAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/blur_controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.BlurController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/blur_controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.BlurController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/blur_controller.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.BlurEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "blurId", 
    "config", 
    "disable", 
    "enable", 
    "fini", 
    "updateConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBlurEffect"
  ]
}

### gui.game_control.blur_controller.BlurEffect.blurId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.blur_controller.BlurEffect"
}

### gui.game_control.blur_controller.BlurEffect.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.blur_controller.BlurEffect"
}

### gui.game_control.blur_controller.BlurEffect.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.BlurEffect.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.BlurEffect.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.BlurEffect.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.BlurManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_activeBlur", 
    "_findBlurToRestore", 
    "_isBlurInCache", 
    "_validateCache", 
    "clear", 
    "fini", 
    "registerBlur", 
    "unregisterBlur", 
    "updateBlur"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.blur_controller.BlurManager._activeBlur

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.BlurManager._findBlurToRestore

- Kind: method
- Signature: (self, blurCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blurCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.BlurManager._isBlurInCache

- Kind: method
- Signature: (self, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blur"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.BlurManager._validateCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.BlurManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.BlurManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.BlurManager.registerBlur

- Kind: method
- Signature: (self, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blur"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.BlurManager.unregisterBlur

- Kind: method
- Signature: (self, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blur"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.BlurManager.updateBlur

- Kind: method
- Signature: (self, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.BlurManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blur"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.IBlurController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "createBlur", 
    "getSettingsByAlias"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.blur_controller.IBlurController.createBlur

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.IBlurController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller.IBlurController.getSettingsByAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.blur_controller.IBlurController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.blur_controller._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.game_control.blur_controller.readBlurSettings

- Kind: function
- Signature: (xmlConfigPath=gui/blur_settings.xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlConfigPath"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "gui/blur_settings.xml"
    ], 
    "filename": "scripts/client/gui/doc_loaders/blur_loader.py", 
    "first_line": 9, 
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

- gui.game_control.blur_controller.BlurController — DECLARES_METHOD → gui.game_control.blur_controller.BlurController.createBlur (Runtime class dictionary)
- gui.game_control.blur_controller.BlurController — DECLARES_METHOD → gui.game_control.blur_controller.BlurController.fini (Runtime class dictionary)
- gui.game_control.blur_controller.BlurController — DECLARES_METHOD → gui.game_control.blur_controller.BlurController.getSettingsByAlias (Runtime class dictionary)
- gui.game_control.blur_controller.BlurController — DECLARES_METHOD → gui.game_control.blur_controller.BlurController.init (Runtime class dictionary)
- gui.game_control.blur_controller.BlurController — DECLARES_METHOD → gui.game_control.blur_controller.BlurController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.blur_controller.BlurController — INHERITS → skeletons.gui.game_control.IBlurController (Runtime class __bases__)
- gui.game_control.blur_controller.BlurEffect — DECLARES_METHOD → gui.game_control.blur_controller.BlurEffect.disable (Runtime class dictionary)
- gui.game_control.blur_controller.BlurEffect — DECLARES_METHOD → gui.game_control.blur_controller.BlurEffect.enable (Runtime class dictionary)
- gui.game_control.blur_controller.BlurEffect — DECLARES_METHOD → gui.game_control.blur_controller.BlurEffect.fini (Runtime class dictionary)
- gui.game_control.blur_controller.BlurEffect — DECLARES_METHOD → gui.game_control.blur_controller.BlurEffect.updateConfig (Runtime class dictionary)
- gui.game_control.blur_controller.BlurEffect — DECLARES_PROPERTY → gui.game_control.blur_controller.BlurEffect.blurId (Runtime property descriptor)
- gui.game_control.blur_controller.BlurEffect — DECLARES_PROPERTY → gui.game_control.blur_controller.BlurEffect.config (Runtime property descriptor)
- gui.game_control.blur_controller.BlurEffect — INHERITS → skeletons.gui.game_control.IBlurEffect (Runtime class __bases__)
- gui.game_control.blur_controller.BlurManager — DECLARES_METHOD → gui.game_control.blur_controller.BlurManager._activeBlur (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager — DECLARES_METHOD → gui.game_control.blur_controller.BlurManager._findBlurToRestore (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager — DECLARES_METHOD → gui.game_control.blur_controller.BlurManager._isBlurInCache (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager — DECLARES_METHOD → gui.game_control.blur_controller.BlurManager._validateCache (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager — DECLARES_METHOD → gui.game_control.blur_controller.BlurManager.clear (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager — DECLARES_METHOD → gui.game_control.blur_controller.BlurManager.fini (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager — DECLARES_METHOD → gui.game_control.blur_controller.BlurManager.registerBlur (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager — DECLARES_METHOD → gui.game_control.blur_controller.BlurManager.unregisterBlur (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager — DECLARES_METHOD → gui.game_control.blur_controller.BlurManager.updateBlur (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.blur_controller.IBlurController — DECLARES_METHOD → gui.game_control.blur_controller.IBlurController.createBlur (Runtime class dictionary)
- gui.game_control.blur_controller.IBlurController — DECLARES_METHOD → gui.game_control.blur_controller.IBlurController.getSettingsByAlias (Runtime class dictionary)
- gui.game_control.blur_controller.IBlurController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.blur_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.blur_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:20Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 28 relationships.
