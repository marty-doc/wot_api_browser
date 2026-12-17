# gui.impl runtime API

- Module: gui.impl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:50Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.impl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "IFullscreenManager", 
    "IGameStateTracker", 
    "IGuiLoader", 
    "INotificationWindowController", 
    "absolute_import", 
    "auxiliary", 
    "backport", 
    "battle", 
    "common", 
    "dialogs", 
    "gen", 
    "getGuiImplConfig", 
    "gui_decorators", 
    "gui_factories", 
    "gui_loader", 
    "lobby", 
    "optimization_manager", 
    "pub", 
    "typing", 
    "utils", 
    "wrappers"
  ]
}

### gui.impl.IFullscreenManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "fini", 
    "init", 
    "setEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.IFullscreenManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.IFullscreenManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.IFullscreenManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.IFullscreenManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.IFullscreenManager.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.IFullscreenManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.IGameStateTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addController", 
    "onAccountShowGUI", 
    "removeController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.IGameStateTracker.addController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.IGameStateTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.IGameStateTracker.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.IGameStateTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.IGameStateTracker.removeController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.IGameStateTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

### gui.impl.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

### gui.impl.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

### gui.impl.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

### gui.impl.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

### gui.impl.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

### gui.impl.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

### gui.impl.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

### gui.impl.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

### gui.impl.INotificationWindowController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.INotificationWindowController.activeQueueLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.INotificationWindowController"
}

### gui.impl.INotificationWindowController.append

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.INotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.INotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.INotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.INotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.INotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.INotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.INotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.INotificationWindowController.postponedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.INotificationWindowController"
}

### gui.impl.INotificationWindowController.releasePostponed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fireReleased"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.INotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.getGuiImplConfig

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "manager"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/__init__.py", 
    "first_line": 16, 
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

- gui.impl.IFullscreenManager — DECLARES_METHOD → gui.impl.IFullscreenManager.fini (Runtime class dictionary)
- gui.impl.IFullscreenManager — DECLARES_METHOD → gui.impl.IFullscreenManager.init (Runtime class dictionary)
- gui.impl.IFullscreenManager — DECLARES_METHOD → gui.impl.IFullscreenManager.setEnabled (Runtime class dictionary)
- gui.impl.IFullscreenManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.IGameStateTracker — DECLARES_METHOD → gui.impl.IGameStateTracker.addController (Runtime class dictionary)
- gui.impl.IGameStateTracker — DECLARES_METHOD → gui.impl.IGameStateTracker.onAccountShowGUI (Runtime class dictionary)
- gui.impl.IGameStateTracker — DECLARES_METHOD → gui.impl.IGameStateTracker.removeController (Runtime class dictionary)
- gui.impl.IGameStateTracker — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.IGuiLoader — DECLARES_METHOD → gui.impl.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.IGuiLoader — DECLARES_METHOD → gui.impl.IGuiLoader.init (Runtime class dictionary)
- gui.impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.INotificationWindowController — DECLARES_METHOD → gui.impl.INotificationWindowController.append (Runtime class dictionary)
- gui.impl.INotificationWindowController — DECLARES_METHOD → gui.impl.INotificationWindowController.clear (Runtime class dictionary)
- gui.impl.INotificationWindowController — DECLARES_METHOD → gui.impl.INotificationWindowController.hasLock (Runtime class dictionary)
- gui.impl.INotificationWindowController — DECLARES_METHOD → gui.impl.INotificationWindowController.hasWindow (Runtime class dictionary)
- gui.impl.INotificationWindowController — DECLARES_METHOD → gui.impl.INotificationWindowController.isEnabled (Runtime class dictionary)
- gui.impl.INotificationWindowController — DECLARES_METHOD → gui.impl.INotificationWindowController.isExecuting (Runtime class dictionary)
- gui.impl.INotificationWindowController — DECLARES_METHOD → gui.impl.INotificationWindowController.lock (Runtime class dictionary)
- gui.impl.INotificationWindowController — DECLARES_METHOD → gui.impl.INotificationWindowController.postponeActive (Runtime class dictionary)
- gui.impl.INotificationWindowController — DECLARES_METHOD → gui.impl.INotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.impl.INotificationWindowController — DECLARES_METHOD → gui.impl.INotificationWindowController.unlock (Runtime class dictionary)
- gui.impl.INotificationWindowController — DECLARES_PROPERTY → gui.impl.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.impl.INotificationWindowController — DECLARES_PROPERTY → gui.impl.INotificationWindowController.postponedCount (Runtime property descriptor)
- gui.impl.INotificationWindowController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl — IMPORTS → gui.impl.auxiliary (Runtime module namespace reference)
- gui.impl — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl — IMPORTS → gui.impl.battle (Runtime module namespace reference)
- gui.impl — IMPORTS → gui.impl.common (Runtime module namespace reference)
- gui.impl — IMPORTS → gui.impl.dialogs (Runtime module namespace reference)
- gui.impl — IMPORTS → gui.impl.gen (Runtime module namespace reference)
- gui.impl — IMPORTS → gui.impl.gui_decorators (Runtime module namespace reference)
- gui.impl — IMPORTS → gui.impl.gui_factories (Runtime module namespace reference)
- gui.impl — IMPORTS → gui.impl.gui_loader (Runtime module namespace reference)
- gui.impl — IMPORTS → gui.impl.lobby (Runtime module namespace reference)
- gui.impl — IMPORTS → gui.impl.optimization_manager (Runtime module namespace reference)
- gui.impl — IMPORTS → gui.impl.pub (Runtime module namespace reference)
- gui.impl — IMPORTS → gui.impl.utils (Runtime module namespace reference)
- gui.impl — IMPORTS → gui.impl.wrappers (Runtime module namespace reference)
- gui.impl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:50Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 48 relationships.
