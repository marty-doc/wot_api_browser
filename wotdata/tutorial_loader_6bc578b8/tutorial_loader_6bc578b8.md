# tutorial.loader runtime API

- Module: tutorial.loader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:51Z
- Symbols: 164
- Resources: 0

## Runtime symbols

### tutorial.loader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AppLoaderListener", 
    "BigWorld", 
    "GlobalStorage", 
    "GuiController", 
    "HintsManager", 
    "ITutorialLoader", 
    "RunCtx", 
    "ScaleformGuiImpl", 
    "SoftException", 
    "TutorialLoader", 
    "WulfGuiImpl", 
    "_BATTLE_DISPATCHER", 
    "_BATTLE_GUI_CONFIG", 
    "_LOBBY_DISPATCHER", 
    "_LOBBY_GUI_CONFIG", 
    "_SETTINGS", 
    "_cache", 
    "_getGuiImplementations", 
    "_logger", 
    "_settings", 
    "absolute_import", 
    "account_helpers", 
    "core", 
    "g_currentVehicle", 
    "loadDescriptorData", 
    "logging", 
    "typing", 
    "weakref"
  ]
}

### tutorial.loader.AppLoaderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_AppLoaderListener__onGUISpaceBeforeEnter", 
    "_AppLoaderListener__onGUISpaceEntered", 
    "_AppLoaderListener__onGUISpaceLeft", 
    "appLoader", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.loader.AppLoaderListener._AppLoaderListener__onGUISpaceBeforeEnter

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.AppLoaderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/listener.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.AppLoaderListener._AppLoaderListener__onGUISpaceEntered

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.AppLoaderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/listener.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.AppLoaderListener._AppLoaderListener__onGUISpaceLeft

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.AppLoaderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/listener.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.AppLoaderListener.start

- Kind: method
- Signature: (self, loader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.AppLoaderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loader"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/listener.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.AppLoaderListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.AppLoaderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/listener.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GlobalStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_GlobalStorage__default", 
    "_GlobalStorage__storage", 
    "all", 
    "attribute", 
    "clearFlags", 
    "getValue", 
    "onSetValue", 
    "setFlags", 
    "setValue", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.loader.GlobalStorage.all

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GlobalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GlobalStorage.clearFlags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GlobalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GlobalStorage.getValue

- Kind: method
- Signature: (cls, attribute)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GlobalStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "attribute"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GlobalStorage.setFlags

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GlobalStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GlobalStorage.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GlobalStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "attribute", 
      "value", 
      "showImmediately"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GlobalStorage.value

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GlobalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/control/context.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "_GuiController__addImplsListeners", 
    "_GuiController__descriptions", 
    "_GuiController__doHideEffect", 
    "_GuiController__doSetComponentProps", 
    "_GuiController__doShowEffect", 
    "_GuiController__getClientTrigger", 
    "_GuiController__getComponentViewID", 
    "_GuiController__guiImpls", 
    "_GuiController__hintsWithClientTriggers", 
    "_GuiController__onComponentDisposed", 
    "_GuiController__onComponentFound", 
    "_GuiController__onComponentFoundHandlers", 
    "_GuiController__onEffectCompleted", 
    "_GuiController__onGuiInited", 
    "_GuiController__onTriggerActivated", 
    "_GuiController__removeImplsListeners", 
    "_GuiController__setDescriptions", 
    "_GuiController__setEnabled", 
    "_GuiController__setTriggers", 
    "_GuiController__tryToSetupGui", 
    "_componentProps", 
    "_componentViewBindings", 
    "_components", 
    "_config", 
    "_getGui", 
    "_isEnabled", 
    "_pendingComponentAnimations", 
    "_validate", 
    "clear", 
    "clearTriggers", 
    "closeInteractiveHint", 
    "fini", 
    "getFoundComponentsIDs", 
    "getViewTutorialID", 
    "init", 
    "playComponentAnimation", 
    "setComponentProps", 
    "setCriteria", 
    "setHintsWithClientTriggers", 
    "setTriggers", 
    "setViewCriteria", 
    "setup", 
    "setupViewContextHints", 
    "showInteractiveHint", 
    "stopComponentAnimation"
  ], 
  "bases": [
    "skeletons.tutorial.IGuiController"
  ]
}

### tutorial.loader.GuiController._GuiController__addImplsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController._GuiController__doHideEffect

- Kind: method
- Signature: (self, componentID, effectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "effectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController._GuiController__doSetComponentProps

- Kind: method
- Signature: (self, componentID, props)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "props"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController._GuiController__doShowEffect

- Kind: method
- Signature: (self, componentID, effectType, effectData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "componentID", 
      "effectType", 
      "effectData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController._GuiController__getClientTrigger

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController._GuiController__getComponentViewID

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController._GuiController__onComponentDisposed

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController._GuiController__onComponentFound

- Kind: method
- Signature: (self, gui, componentID, viewTutorialID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gui", 
      "componentID", 
      "viewTutorialID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController._GuiController__onEffectCompleted

- Kind: method
- Signature: (self, componentID, effectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "effectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController._GuiController__onGuiInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController._GuiController__onTriggerActivated

- Kind: method
- Signature: (self, componentID, triggerType, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "componentID", 
      "triggerType", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController._GuiController__removeImplsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController._GuiController__setDescriptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController._GuiController__setEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController._GuiController__setTriggers

- Kind: method
- Signature: (self, componentID, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "triggers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController._GuiController__tryToSetupGui

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController._getGui

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController._validate

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController.clearTriggers

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController.closeInteractiveHint

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController.getFoundComponentsIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController.getViewTutorialID

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController.init

- Kind: method
- Signature: (self, guiProviders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiProviders"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController.playComponentAnimation

- Kind: method
- Signature: (self, componentID, animType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "animType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController.setComponentProps

- Kind: method
- Signature: (self, componentID, props)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "props"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController.setCriteria

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController.setHintsWithClientTriggers

- Kind: method
- Signature: (self, clientTriggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientTriggers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController.setTriggers

- Kind: method
- Signature: (self, componentID, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "triggers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController.setViewCriteria

- Kind: method
- Signature: (self, componentID, viewUniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "viewUniqueName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController.setup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isEnabled", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController.setupViewContextHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "viewTutorialID", 
      "hintsData", 
      "hintsArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController.showInteractiveHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "componentID", 
      "content", 
      "triggers", 
      "silent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.GuiController.stopComponentAnimation

- Kind: method
- Signature: (self, componentID, animType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.GuiController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "animType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/controller.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_HintsManager__activeHints", 
    "_HintsManager__checkConditions", 
    "_HintsManager__filterByConditionId", 
    "_HintsManager__filterByLimitedUIRule", 
    "_HintsManager__filterConditions", 
    "_HintsManager__getActiveHintIdByItemId", 
    "_HintsManager__hideHint", 
    "_HintsManager__hintsWithClientTriggers", 
    "_HintsManager__loadHintsData", 
    "_HintsManager__onGUIInput", 
    "_HintsManager__onGUILoaded", 
    "_HintsManager__onGlobalConditionValueChanged", 
    "_HintsManager__onImportantHintShowing", 
    "_HintsManager__onItemEnabledChanged", 
    "_HintsManager__onItemFound", 
    "_HintsManager__onItemLost", 
    "_HintsManager__onItemVisibleChanged", 
    "_HintsManager__onSettingsChanged", 
    "_HintsManager__onUpdateTutorialHints", 
    "_HintsManager__postponedHints", 
    "_HintsManager__setTriggeredComponents", 
    "_HintsManager__settingsCore", 
    "_HintsManager__showHint", 
    "_HintsManager__startSettingsListening", 
    "_HintsManager__stopOnceOnlyHint", 
    "_HintsManager__stopSettingsListening", 
    "_HintsManager__tryPushPostponed", 
    "_HintsManager__tutorialLoader", 
    "_HintsManager__updateItemState", 
    "_data", 
    "_gui", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.loader.HintsManager._HintsManager__checkConditions

- Kind: method
- Signature: (hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__filterByConditionId

- Kind: method
- Signature: (condition, conditionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "condition", 
      "conditionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__filterByLimitedUIRule

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "condition", 
      "conditionId", 
      "arguments"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__filterConditions

- Kind: method
- Signature: (conditions, filterFunction, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "conditions", 
      "filterFunction"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__getActiveHintIdByItemId

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__hideHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemID", 
      "hintID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__loadHintsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__onGUIInput

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__onGUILoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__onGlobalConditionValueChanged

- Kind: method
- Signature: (self, conditionId, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "conditionId", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__onImportantHintShowing

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__onItemEnabledChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__onItemFound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemID", 
      "silent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__onItemLost

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__onItemVisibleChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__onUpdateTutorialHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "conditionId", 
      "state", 
      "arguments"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__setTriggeredComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__showHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hint", 
      "silent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__startSettingsListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__stopOnceOnlyHint

- Kind: method
- Signature: (self, itemID, hintID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemID", 
      "hintID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__stopSettingsListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__tryPushPostponed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager._HintsManager__updateItemState

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.HintsManager.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.HintsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/hints_manager.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ITutorialLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "fini", 
    "gui", 
    "hintsManager", 
    "init", 
    "isRunning", 
    "isTutorialStopped", 
    "refuse", 
    "run", 
    "stop", 
    "tutorial", 
    "tutorialID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.loader.ITutorialLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ITutorialLoader.gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.ITutorialLoader"
}

### tutorial.loader.ITutorialLoader.hintsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.ITutorialLoader"
}

### tutorial.loader.ITutorialLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ITutorialLoader.isRunning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.ITutorialLoader"
}

### tutorial.loader.ITutorialLoader.isTutorialStopped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ITutorialLoader.refuse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ITutorialLoader.run

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ITutorialLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsID", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ITutorialLoader.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ITutorialLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "restore"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ITutorialLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.ITutorialLoader"
}

### tutorial.loader.ITutorialLoader.tutorialID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.ITutorialLoader"
}

### tutorial.loader.RunCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "battlesCount", 
    "bonusCompleted", 
    "byRequest", 
    "cache", 
    "canResolveChapterOnStart", 
    "databaseID", 
    "globalFlags", 
    "initialChapter", 
    "isAfterBattle", 
    "isFirstStart", 
    "newbieBattlesCount", 
    "restart"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.loader.ScaleformGuiImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ScaleformGuiImpl__appLoader", 
    "_ScaleformGuiImpl__onBeforeEnterSpace", 
    "_ScaleformGuiImpl__onComponentDisposed", 
    "_ScaleformGuiImpl__onComponentFound", 
    "_ScaleformGuiImpl__onEffectCompleted", 
    "_ScaleformGuiImpl__onProxyCreated", 
    "_ScaleformGuiImpl__onTriggerActivated", 
    "_ScaleformGuiImpl__setProxy", 
    "clear", 
    "fini", 
    "hideEffect", 
    "isInited", 
    "setCriteria", 
    "setDescriptions", 
    "setSystemEnabled", 
    "setTriggers", 
    "setViewCriteria", 
    "showEffect", 
    "supportedViewTypes"
  ], 
  "bases": [
    "tutorial.gui.IGuiImpl"
  ]
}

### tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onBeforeEnterSpace

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onComponentDisposed

- Kind: method
- Signature: (self, componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onComponentFound

- Kind: method
- Signature: (self, componentId, viewTutorialId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentId", 
      "viewTutorialId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onEffectCompleted

- Kind: method
- Signature: (self, componentId, effectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentId", 
      "effectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onProxyCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onTriggerActivated

- Kind: method
- Signature: (self, componentId, triggerId, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "componentId", 
      "triggerId", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__setProxy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ScaleformGuiImpl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ScaleformGuiImpl.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ScaleformGuiImpl.hideEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "componentID", 
      "viewID", 
      "effectType", 
      "effectBuilder"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ScaleformGuiImpl.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ScaleformGuiImpl.setCriteria

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ScaleformGuiImpl.setDescriptions

- Kind: method
- Signature: (self, descriptions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ScaleformGuiImpl.setSystemEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ScaleformGuiImpl.setTriggers

- Kind: method
- Signature: (self, componentID, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "triggers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ScaleformGuiImpl.setViewCriteria

- Kind: method
- Signature: (self, componentID, viewUniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "viewUniqueName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ScaleformGuiImpl.showEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "componentID", 
      "viewID", 
      "effectType", 
      "effectData", 
      "effectBuilder"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.ScaleformGuiImpl.supportedViewTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.ScaleformGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/gui_impl.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.SoftException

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

### tutorial.loader.TutorialLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_TutorialLoader__doAutoRun", 
    "_TutorialLoader__doClear", 
    "_TutorialLoader__doRestore", 
    "_TutorialLoader__doRun", 
    "_TutorialLoader__doStop", 
    "_TutorialLoader__doStopHints", 
    "_TutorialLoader__onTutorialStopped", 
    "_TutorialLoader__setDispatcher", 
    "_TutorialLoader__updateConditionalState", 
    "beforeEnterBattle", 
    "beforeEnterLobby", 
    "fini", 
    "goToBattle", 
    "goToBattleLoading", 
    "goToLobby", 
    "goToLogin", 
    "gui", 
    "hintsManager", 
    "init", 
    "isRunning", 
    "isTutorialStopped", 
    "leaveBattle", 
    "leaveLobby", 
    "refuse", 
    "run", 
    "stop", 
    "tutorial", 
    "tutorialID"
  ], 
  "bases": [
    "skeletons.tutorial.ITutorialLoader"
  ]
}

### tutorial.loader.TutorialLoader._TutorialLoader__doAutoRun

- Kind: method
- Signature: (self, seq, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seq", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader._TutorialLoader__doClear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader._TutorialLoader__doRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader._TutorialLoader__doRun

- Kind: method
- Signature: (self, settings, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settings", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader._TutorialLoader__doStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader._TutorialLoader__doStopHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader._TutorialLoader__onTutorialStopped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader._TutorialLoader__setDispatcher

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader._TutorialLoader__updateConditionalState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader.beforeEnterBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader.beforeEnterLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader.goToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader.goToBattleLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader.goToLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader.goToLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader.gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.TutorialLoader"
}

### tutorial.loader.TutorialLoader.hintsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.TutorialLoader"
}

### tutorial.loader.TutorialLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader.isRunning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.TutorialLoader"
}

### tutorial.loader.TutorialLoader.isTutorialStopped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader.leaveBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader.leaveLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader.refuse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader.run

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsID", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.TutorialLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "restore"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.TutorialLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.TutorialLoader"
}

### tutorial.loader.TutorialLoader.tutorialID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.TutorialLoader"
}

### tutorial.loader.WulfGuiImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_FORCE_PROXIED_TRIGGERS", 
    "_PROXIED_TRIGGERS", 
    "_SUPPORTED_EFFECTS", 
    "_SUPPORTED_TRIGGERS", 
    "_WulfGuiImpl__onComponentDisposed", 
    "_WulfGuiImpl__onComponentFound", 
    "_WulfGuiImpl__onEffectCompleted", 
    "_WulfGuiImpl__onTriggerActivated", 
    "clear", 
    "fini", 
    "hideEffect", 
    "isInited", 
    "setCriteria", 
    "setDescriptions", 
    "setSystemEnabled", 
    "setTriggers", 
    "setViewCriteria", 
    "showEffect", 
    "supportedViewTypes"
  ], 
  "bases": [
    "tutorial.gui.IGuiImpl"
  ]
}

### tutorial.loader.WulfGuiImpl._WulfGuiImpl__onComponentDisposed

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.WulfGuiImpl._WulfGuiImpl__onComponentFound

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.WulfGuiImpl._WulfGuiImpl__onEffectCompleted

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tutorial.loader.WulfGuiImpl._WulfGuiImpl__onTriggerActivated

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tutorial.loader.WulfGuiImpl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.WulfGuiImpl.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.WulfGuiImpl.hideEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "componentID", 
      "viewID", 
      "effectType", 
      "effectBuilder"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.WulfGuiImpl.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.WulfGuiImpl.setCriteria

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.WulfGuiImpl.setDescriptions

- Kind: method
- Signature: (self, descriptions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.WulfGuiImpl.setSystemEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.WulfGuiImpl.setTriggers

- Kind: method
- Signature: (self, componentID, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "triggers"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.WulfGuiImpl.setViewCriteria

- Kind: method
- Signature: (self, componentID, viewUniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "viewUniqueName"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.WulfGuiImpl.showEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "componentID", 
      "viewID", 
      "effectType", 
      "effectData", 
      "effectBuilder"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader.WulfGuiImpl.supportedViewTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.loader.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader._BATTLE_DISPATCHER

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "module", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "clazz", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "args", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "tutorial.settings._ClassPath"
}

### tutorial.loader._BATTLE_GUI_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### tutorial.loader._LOBBY_DISPATCHER

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "module", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "clazz", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "args", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "tutorial.settings._ClassPath"
}

### tutorial.loader._LOBBY_GUI_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### tutorial.loader._SETTINGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "SALES_TRIGGERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.loader._getGuiImplementations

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
    "filename": "scripts/client/tutorial/loader.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.loader._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### tutorial.loader.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### tutorial.loader.loadDescriptorData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "setting", 
      "exParsers", 
      "clearCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/tutorial/doc_loader/__init__.py", 
    "first_line": 17, 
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

- tutorial.loader.AppLoaderListener — DECLARES_METHOD → tutorial.loader.AppLoaderListener._AppLoaderListener__onGUISpaceBeforeEnter (Runtime class dictionary)
- tutorial.loader.AppLoaderListener — DECLARES_METHOD → tutorial.loader.AppLoaderListener._AppLoaderListener__onGUISpaceEntered (Runtime class dictionary)
- tutorial.loader.AppLoaderListener — DECLARES_METHOD → tutorial.loader.AppLoaderListener._AppLoaderListener__onGUISpaceLeft (Runtime class dictionary)
- tutorial.loader.AppLoaderListener — DECLARES_METHOD → tutorial.loader.AppLoaderListener.start (Runtime class dictionary)
- tutorial.loader.AppLoaderListener — DECLARES_METHOD → tutorial.loader.AppLoaderListener.stop (Runtime class dictionary)
- tutorial.loader.AppLoaderListener — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.loader.GlobalStorage — DECLARES_METHOD → tutorial.loader.GlobalStorage.all (Runtime class dictionary)
- tutorial.loader.GlobalStorage — DECLARES_METHOD → tutorial.loader.GlobalStorage.clearFlags (Runtime class dictionary)
- tutorial.loader.GlobalStorage — DECLARES_METHOD → tutorial.loader.GlobalStorage.getValue (Runtime class dictionary)
- tutorial.loader.GlobalStorage — DECLARES_METHOD → tutorial.loader.GlobalStorage.setFlags (Runtime class dictionary)
- tutorial.loader.GlobalStorage — DECLARES_METHOD → tutorial.loader.GlobalStorage.setValue (Runtime class dictionary)
- tutorial.loader.GlobalStorage — DECLARES_METHOD → tutorial.loader.GlobalStorage.value (Runtime class dictionary)
- tutorial.loader.GlobalStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._GuiController__addImplsListeners (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._GuiController__doHideEffect (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._GuiController__doSetComponentProps (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._GuiController__doShowEffect (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._GuiController__getClientTrigger (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._GuiController__getComponentViewID (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._GuiController__onComponentDisposed (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._GuiController__onComponentFound (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._GuiController__onEffectCompleted (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._GuiController__onGuiInited (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._GuiController__onTriggerActivated (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._GuiController__removeImplsListeners (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._GuiController__setDescriptions (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._GuiController__setEnabled (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._GuiController__setTriggers (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._GuiController__tryToSetupGui (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._getGui (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController._validate (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController.clear (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController.clearTriggers (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController.closeInteractiveHint (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController.fini (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController.getFoundComponentsIDs (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController.getViewTutorialID (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController.init (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController.playComponentAnimation (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController.setComponentProps (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController.setCriteria (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController.setHintsWithClientTriggers (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController.setTriggers (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController.setViewCriteria (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController.setup (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController.setupViewContextHints (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController.showInteractiveHint (Runtime class dictionary)
- tutorial.loader.GuiController — DECLARES_METHOD → tutorial.loader.GuiController.stopComponentAnimation (Runtime class dictionary)
- tutorial.loader.GuiController — INHERITS → skeletons.tutorial.IGuiController (Runtime class __bases__)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__checkConditions (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__filterByConditionId (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__filterByLimitedUIRule (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__filterConditions (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__getActiveHintIdByItemId (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__hideHint (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__loadHintsData (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__onGUIInput (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__onGUILoaded (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__onGlobalConditionValueChanged (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__onImportantHintShowing (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__onItemEnabledChanged (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__onItemFound (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__onItemLost (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__onItemVisibleChanged (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__onSettingsChanged (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__onUpdateTutorialHints (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__setTriggeredComponents (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__showHint (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__startSettingsListening (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__stopOnceOnlyHint (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__stopSettingsListening (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__tryPushPostponed (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager._HintsManager__updateItemState (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager.start (Runtime class dictionary)
- tutorial.loader.HintsManager — DECLARES_METHOD → tutorial.loader.HintsManager.stop (Runtime class dictionary)
- tutorial.loader.HintsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.loader.ITutorialLoader — DECLARES_METHOD → tutorial.loader.ITutorialLoader.fini (Runtime class dictionary)
- tutorial.loader.ITutorialLoader — DECLARES_METHOD → tutorial.loader.ITutorialLoader.init (Runtime class dictionary)
- tutorial.loader.ITutorialLoader — DECLARES_METHOD → tutorial.loader.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- tutorial.loader.ITutorialLoader — DECLARES_METHOD → tutorial.loader.ITutorialLoader.refuse (Runtime class dictionary)
- tutorial.loader.ITutorialLoader — DECLARES_METHOD → tutorial.loader.ITutorialLoader.run (Runtime class dictionary)
- tutorial.loader.ITutorialLoader — DECLARES_METHOD → tutorial.loader.ITutorialLoader.stop (Runtime class dictionary)
- tutorial.loader.ITutorialLoader — DECLARES_PROPERTY → tutorial.loader.ITutorialLoader.gui (Runtime property descriptor)
- tutorial.loader.ITutorialLoader — DECLARES_PROPERTY → tutorial.loader.ITutorialLoader.hintsManager (Runtime property descriptor)
- tutorial.loader.ITutorialLoader — DECLARES_PROPERTY → tutorial.loader.ITutorialLoader.isRunning (Runtime property descriptor)
- tutorial.loader.ITutorialLoader — DECLARES_PROPERTY → tutorial.loader.ITutorialLoader.tutorial (Runtime property descriptor)
- tutorial.loader.ITutorialLoader — DECLARES_PROPERTY → tutorial.loader.ITutorialLoader.tutorialID (Runtime property descriptor)
- tutorial.loader.ITutorialLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.loader.RunCtx — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onBeforeEnterSpace (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onComponentDisposed (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onComponentFound (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onEffectCompleted (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onProxyCreated (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onTriggerActivated (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__setProxy (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl.clear (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl.fini (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl.hideEffect (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl.isInited (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl.setCriteria (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl.setDescriptions (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl.setSystemEnabled (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl.setTriggers (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl.setViewCriteria (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl.showEffect (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — DECLARES_METHOD → tutorial.loader.ScaleformGuiImpl.supportedViewTypes (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl — INHERITS → tutorial.gui.IGuiImpl (Runtime class __bases__)
- tutorial.loader.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader._TutorialLoader__doAutoRun (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader._TutorialLoader__doClear (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader._TutorialLoader__doRestore (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader._TutorialLoader__doRun (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader._TutorialLoader__doStop (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader._TutorialLoader__doStopHints (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader._TutorialLoader__onTutorialStopped (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader._TutorialLoader__setDispatcher (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader._TutorialLoader__updateConditionalState (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader.beforeEnterBattle (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader.beforeEnterLobby (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader.fini (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader.goToBattle (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader.goToBattleLoading (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader.goToLobby (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader.goToLogin (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader.init (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader.isTutorialStopped (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader.leaveBattle (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader.leaveLobby (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader.refuse (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader.run (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_METHOD → tutorial.loader.TutorialLoader.stop (Runtime class dictionary)
- tutorial.loader.TutorialLoader — DECLARES_PROPERTY → tutorial.loader.TutorialLoader.gui (Runtime property descriptor)
- tutorial.loader.TutorialLoader — DECLARES_PROPERTY → tutorial.loader.TutorialLoader.hintsManager (Runtime property descriptor)
- tutorial.loader.TutorialLoader — DECLARES_PROPERTY → tutorial.loader.TutorialLoader.isRunning (Runtime property descriptor)
- tutorial.loader.TutorialLoader — DECLARES_PROPERTY → tutorial.loader.TutorialLoader.tutorial (Runtime property descriptor)
- tutorial.loader.TutorialLoader — DECLARES_PROPERTY → tutorial.loader.TutorialLoader.tutorialID (Runtime property descriptor)
- tutorial.loader.TutorialLoader — INHERITS → skeletons.tutorial.ITutorialLoader (Runtime class __bases__)
- tutorial.loader.WulfGuiImpl — DECLARES_METHOD → tutorial.loader.WulfGuiImpl._WulfGuiImpl__onComponentDisposed (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl — DECLARES_METHOD → tutorial.loader.WulfGuiImpl._WulfGuiImpl__onComponentFound (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl — DECLARES_METHOD → tutorial.loader.WulfGuiImpl._WulfGuiImpl__onEffectCompleted (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl — DECLARES_METHOD → tutorial.loader.WulfGuiImpl._WulfGuiImpl__onTriggerActivated (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl — DECLARES_METHOD → tutorial.loader.WulfGuiImpl.clear (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl — DECLARES_METHOD → tutorial.loader.WulfGuiImpl.fini (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl — DECLARES_METHOD → tutorial.loader.WulfGuiImpl.hideEffect (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl — DECLARES_METHOD → tutorial.loader.WulfGuiImpl.isInited (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl — DECLARES_METHOD → tutorial.loader.WulfGuiImpl.setCriteria (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl — DECLARES_METHOD → tutorial.loader.WulfGuiImpl.setDescriptions (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl — DECLARES_METHOD → tutorial.loader.WulfGuiImpl.setSystemEnabled (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl — DECLARES_METHOD → tutorial.loader.WulfGuiImpl.setTriggers (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl — DECLARES_METHOD → tutorial.loader.WulfGuiImpl.setViewCriteria (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl — DECLARES_METHOD → tutorial.loader.WulfGuiImpl.showEffect (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl — DECLARES_METHOD → tutorial.loader.WulfGuiImpl.supportedViewTypes (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl — INHERITS → tutorial.gui.IGuiImpl (Runtime class __bases__)
- tutorial.loader._SETTINGS — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.loader — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- tutorial.loader — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- tutorial.loader — EXPOSES_RUNTIME_INSTANCE → tutorial.settings._ClassPath (Instance found in module global namespace)
- tutorial.loader — IMPORTS → BigWorld (Runtime module namespace reference)
- tutorial.loader — IMPORTS → account_helpers (Runtime module namespace reference)
- tutorial.loader — IMPORTS → logging (Runtime module namespace reference)
- tutorial.loader — IMPORTS → tutorial.cache (Runtime module namespace reference)
- tutorial.loader — IMPORTS → tutorial.core (Runtime module namespace reference)
- tutorial.loader — IMPORTS → tutorial.settings (Runtime module namespace reference)
- tutorial.loader — IMPORTS → typing (Runtime module namespace reference)
- tutorial.loader — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:51Z | runtime_introspection | Read-only REPL inventory: 164 symbols and 167 relationships.
