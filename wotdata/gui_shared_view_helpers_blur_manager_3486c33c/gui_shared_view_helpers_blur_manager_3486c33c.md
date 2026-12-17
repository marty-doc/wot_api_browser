# gui.shared.view_helpers.blur_manager runtime API

- Module: gui.shared.view_helpers.blur_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:58Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### gui.shared.view_helpers.blur_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "Blur", 
    "BlurEffect", 
    "BlurManager", 
    "CachedBlur", 
    "GUI", 
    "IAppLoader", 
    "IBlurController", 
    "IBlurEffect", 
    "ImmediateSceneBlur", 
    "ImmediateSceneBlurConfig", 
    "Int32IDGenerator", 
    "SceneBlur", 
    "SceneBlurConfig", 
    "UILayerBlur", 
    "UILayerBlurConfig", 
    "_DEFAULT_BLUR_ANIM_REPEAT_COUNT", 
    "_DEFAULT_UI_BLUR_RADIUS", 
    "_SPACE", 
    "_idsGenerator", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "deque", 
    "findFirst", 
    "isnan", 
    "listvalues", 
    "logging", 
    "typing", 
    "weakref"
  ]
}

### gui.shared.view_helpers.blur_manager.Blur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "apply", 
    "disable", 
    "getSpecificConfig", 
    "register", 
    "unregister"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager.Blur.apply

- Kind: method
- Signature: (cls, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.Blur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "blur"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.Blur.disable

- Kind: method
- Signature: (cls, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.Blur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "blur"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.Blur.getSpecificConfig

- Kind: method
- Signature: (cls, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.Blur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.Blur.register

- Kind: method
- Signature: (cls, prevBlur, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.Blur", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prevBlur", 
      "blur"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.Blur.unregister

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.Blur", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "blur", 
      "restoredBlur"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.BlurEffect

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

### gui.shared.view_helpers.blur_manager.BlurEffect.blurId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect"
}

### gui.shared.view_helpers.blur_manager.BlurEffect.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect"
}

### gui.shared.view_helpers.blur_manager.BlurEffect.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect", 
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

### gui.shared.view_helpers.blur_manager.BlurEffect.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect", 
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

### gui.shared.view_helpers.blur_manager.BlurEffect.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect", 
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

### gui.shared.view_helpers.blur_manager.BlurEffect.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect", 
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

### gui.shared.view_helpers.blur_manager.BlurManager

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

### gui.shared.view_helpers.blur_manager.BlurManager._activeBlur

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager", 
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

### gui.shared.view_helpers.blur_manager.BlurManager._findBlurToRestore

- Kind: method
- Signature: (self, blurCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager", 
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

### gui.shared.view_helpers.blur_manager.BlurManager._isBlurInCache

- Kind: method
- Signature: (self, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager", 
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

### gui.shared.view_helpers.blur_manager.BlurManager._validateCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager", 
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

### gui.shared.view_helpers.blur_manager.BlurManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager", 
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

### gui.shared.view_helpers.blur_manager.BlurManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager", 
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

### gui.shared.view_helpers.blur_manager.BlurManager.registerBlur

- Kind: method
- Signature: (self, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager", 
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

### gui.shared.view_helpers.blur_manager.BlurManager.unregisterBlur

- Kind: method
- Signature: (self, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager", 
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

### gui.shared.view_helpers.blur_manager.BlurManager.updateBlur

- Kind: method
- Signature: (self, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager", 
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

### gui.shared.view_helpers.blur_manager.CachedBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager.CachedBlur._CachedBlur__updateRects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.CachedBlur.addRect

- Kind: method
- Signature: (self, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.CachedBlur.changeRect

- Kind: method
- Signature: (self, rectId, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rectId", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.CachedBlur.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

### gui.shared.view_helpers.blur_manager.CachedBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.CachedBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.CachedBlur.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

### gui.shared.view_helpers.blur_manager.CachedBlur.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.CachedBlur.removeRect

- Kind: method
- Signature: (self, rectId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rectId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IBlurController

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

### gui.shared.view_helpers.blur_manager.IBlurController.createBlur

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurController", 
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

### gui.shared.view_helpers.blur_manager.IBlurController.getSettingsByAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurController", 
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

### gui.shared.view_helpers.blur_manager.IBlurEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "config", 
    "disable", 
    "enable", 
    "fini", 
    "updateConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager.IBlurEffect.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurEffect"
}

### gui.shared.view_helpers.blur_manager.IBlurEffect.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IBlurEffect.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IBlurEffect.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.IBlurEffect.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.ImmediateSceneBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "apply", 
    "disable", 
    "getSpecificConfig"
  ], 
  "bases": [
    "gui.shared.view_helpers.blur_manager.Blur"
  ]
}

### gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.apply

- Kind: method
- Signature: (cls, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.ImmediateSceneBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "blur"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.disable

- Kind: method
- Signature: (cls, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.ImmediateSceneBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "blur"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.getSpecificConfig

- Kind: method
- Signature: (cls, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.ImmediateSceneBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.ImmediateSceneBlurConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager.Int32IDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "currSequenceID", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager.Int32IDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.Int32IDGenerator"
}

### gui.shared.view_helpers.blur_manager.Int32IDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.Int32IDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.SceneBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_clearRects", 
    "_globalBlur", 
    "_rects", 
    "apply", 
    "disable", 
    "getSpecificConfig", 
    "unregister"
  ], 
  "bases": [
    "gui.shared.view_helpers.blur_manager.Blur"
  ]
}

### gui.shared.view_helpers.blur_manager.SceneBlur._clearRects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.SceneBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.SceneBlur.apply

- Kind: method
- Signature: (cls, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.SceneBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "blur"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.SceneBlur.disable

- Kind: method
- Signature: (cls, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.SceneBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "blur"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.SceneBlur.getSpecificConfig

- Kind: method
- Signature: (cls, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.SceneBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.SceneBlur.unregister

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.SceneBlur", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "blur", 
      "restoredBlur"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.SceneBlurConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager.UILayerBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "apply", 
    "disable", 
    "getSpecificConfig"
  ], 
  "bases": [
    "gui.shared.view_helpers.blur_manager.Blur"
  ]
}

### gui.shared.view_helpers.blur_manager.UILayerBlur.apply

- Kind: method
- Signature: (cls, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.UILayerBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "blur"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.UILayerBlur.disable

- Kind: method
- Signature: (cls, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.UILayerBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "blur"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.UILayerBlur.getSpecificConfig

- Kind: method
- Signature: (cls, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.UILayerBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.blur_manager.UILayerBlurConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager._DEFAULT_BLUR_ANIM_REPEAT_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.view_helpers.blur_manager._DEFAULT_UI_BLUR_RADIUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.view_helpers.blur_manager._SPACE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager._idsGenerator

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_Int32IDGenerator__currID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_Int32IDGenerator__nextID", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ids_generators.Int32IDGenerator"
}

### gui.shared.view_helpers.blur_manager._logger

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

### gui.shared.view_helpers.blur_manager.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager.findFirst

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

### gui.shared.view_helpers.blur_manager.isnan

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isnan(x) -> bool

Check if float x is not a number (NaN).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isnan(x) -> bool\n\nCheck if float x is not a number (NaN).", 
    "kind": "native_callable"
  }
}

### gui.shared.view_helpers.blur_manager.listvalues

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.view_helpers.blur_manager.BlurEffect — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurEffect.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurEffect — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurEffect.enable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurEffect — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurEffect.fini (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurEffect — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurEffect.updateConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurEffect — DECLARES_PROPERTY → gui.shared.view_helpers.blur_manager.BlurEffect.blurId (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager.BlurEffect — DECLARES_PROPERTY → gui.shared.view_helpers.blur_manager.BlurEffect.config (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager.BlurEffect — INHERITS → skeletons.gui.game_control.IBlurEffect (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager._activeBlur (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager._findBlurToRestore (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager._isBlurInCache (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager._validateCache (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager.clear (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager.fini (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager.registerBlur (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager.unregisterBlur (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager.updateBlur (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.Blur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.Blur.apply (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.Blur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.Blur.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.Blur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.Blur.getSpecificConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.Blur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.Blur.register (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.Blur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.Blur.unregister (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.Blur — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.CachedBlur.addRect (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.CachedBlur.changeRect (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.CachedBlur.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.CachedBlur.enable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.CachedBlur.fini (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.CachedBlur.removeRect (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_PROPERTY → gui.shared.view_helpers.blur_manager.CachedBlur.config (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_PROPERTY → gui.shared.view_helpers.blur_manager.CachedBlur.enabled (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager.CachedBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.attachCursor (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.changeSpace (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.createBattle (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.createLobby (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.detachCursor (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.fini (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.getApp (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.handleKey (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.init (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.showLobby (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.syncCursor (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.IBlurController — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IBlurController.createBlur (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IBlurController — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IBlurController.getSettingsByAlias (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IBlurController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.IBlurEffect — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IBlurEffect.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IBlurEffect — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IBlurEffect.enable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IBlurEffect — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IBlurEffect.fini (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IBlurEffect — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IBlurEffect.updateConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IBlurEffect — DECLARES_PROPERTY → gui.shared.view_helpers.blur_manager.IBlurEffect.config (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager.IBlurEffect — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.ImmediateSceneBlurConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.ImmediateSceneBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.apply (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.ImmediateSceneBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.ImmediateSceneBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.getSpecificConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.ImmediateSceneBlur — INHERITS → gui.shared.view_helpers.blur_manager.Blur (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.Int32IDGenerator — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.Int32IDGenerator.next (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.Int32IDGenerator — DECLARES_PROPERTY → gui.shared.view_helpers.blur_manager.Int32IDGenerator.currSequenceID (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager.Int32IDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.SceneBlurConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.SceneBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.SceneBlur._clearRects (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.SceneBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.SceneBlur.apply (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.SceneBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.SceneBlur.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.SceneBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.SceneBlur.getSpecificConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.SceneBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.SceneBlur.unregister (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.SceneBlur — INHERITS → gui.shared.view_helpers.blur_manager.Blur (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.UILayerBlurConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.UILayerBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.UILayerBlur.apply (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.UILayerBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.UILayerBlur.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.UILayerBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.UILayerBlur.getSpecificConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.UILayerBlur — INHERITS → gui.shared.view_helpers.blur_manager.Blur (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager._SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.view_helpers.blur_manager — EXPOSES_RUNTIME_INSTANCE → ids_generators.Int32IDGenerator (Instance found in module global namespace)
- gui.shared.view_helpers.blur_manager — IMPORTS → GUI (Runtime module namespace reference)
- gui.shared.view_helpers.blur_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.view_helpers.blur_manager — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.view_helpers.blur_manager — IMPORTS → typing (Runtime module namespace reference)
- gui.shared.view_helpers.blur_manager — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:58Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 91 relationships.
