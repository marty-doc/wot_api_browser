# gui.battle_control.view_components runtime API

- Module: gui.battle_control.view_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:19Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### gui.battle_control.view_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ComponentsBridgeError", 
    "IBattleController", 
    "IViewComponentsController", 
    "IViewComponentsCtrlListener", 
    "SoftException", 
    "VIEW_COMPONENT_RULE", 
    "ViewComponentsController", 
    "_ComponentsBridge", 
    "_logger", 
    "absolute_import", 
    "createComponentsBridge", 
    "defaultdict", 
    "logging", 
    "weakref"
  ]
}

### gui.battle_control.view_components.ComponentsBridgeError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.battle_control.view_components.IBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.view_components.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components.IBattleController"
}

### gui.battle_control.view_components.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components.IBattleController"
}

### gui.battle_control.view_components.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components.IBattleController"
}

### gui.battle_control.view_components.IViewComponentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clearViewComponents", 
    "getControllerID", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.view_components.IViewComponentsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components.IViewComponentsController"
}

### gui.battle_control.view_components.IViewComponentsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components.IViewComponentsController"
}

### gui.battle_control.view_components.IViewComponentsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components.IViewComponentsController"
}

### gui.battle_control.view_components.IViewComponentsController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components.IViewComponentsController"
}

### gui.battle_control.view_components.IViewComponentsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components.IViewComponentsController"
}

### gui.battle_control.view_components.IViewComponentsCtrlListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "detachedFromCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.view_components.IViewComponentsCtrlListener.detachedFromCtrl

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components.IViewComponentsCtrlListener"
}

### gui.battle_control.view_components.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.battle_control.view_components.VIEW_COMPONENT_RULE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "NONE", 
    "PROXY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.view_components.ViewComponentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

### gui.battle_control.view_components.ViewComponentsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components.ViewComponentsController"
}

### gui.battle_control.view_components.ViewComponentsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components.ViewComponentsController"
}

### gui.battle_control.view_components._ComponentsBridge

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ComponentsBridge__getIndexByComponentID", 
    "addViewComponent", 
    "clear", 
    "registerController", 
    "registerControllers", 
    "registerViewComponents", 
    "removeViewComponent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.view_components._ComponentsBridge._ComponentsBridge__getIndexByComponentID

- Kind: method
- Signature: (self, ctrlID, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components._ComponentsBridge"
}

### gui.battle_control.view_components._ComponentsBridge.addViewComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components._ComponentsBridge"
}

### gui.battle_control.view_components._ComponentsBridge.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components._ComponentsBridge"
}

### gui.battle_control.view_components._ComponentsBridge.registerController

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components._ComponentsBridge"
}

### gui.battle_control.view_components._ComponentsBridge.registerControllers

- Kind: method
- Signature: (self, *ctrls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components._ComponentsBridge"
}

### gui.battle_control.view_components._ComponentsBridge.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components._ComponentsBridge"
}

### gui.battle_control.view_components._ComponentsBridge.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.view_components._ComponentsBridge"
}

### gui.battle_control.view_components._logger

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

### gui.battle_control.view_components.createComponentsBridge

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.view_components.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.view_components.ComponentsBridgeError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.battle_control.view_components.IBattleController — DECLARES_METHOD → gui.battle_control.view_components.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.view_components.IBattleController — DECLARES_METHOD → gui.battle_control.view_components.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.view_components.IBattleController — DECLARES_METHOD → gui.battle_control.view_components.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.view_components.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.view_components.IViewComponentsController — DECLARES_METHOD → gui.battle_control.view_components.IViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.view_components.IViewComponentsController — DECLARES_METHOD → gui.battle_control.view_components.IViewComponentsController.getControllerID (Runtime class dictionary)
- gui.battle_control.view_components.IViewComponentsController — DECLARES_METHOD → gui.battle_control.view_components.IViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.view_components.IViewComponentsController — DECLARES_METHOD → gui.battle_control.view_components.IViewComponentsController.startControl (Runtime class dictionary)
- gui.battle_control.view_components.IViewComponentsController — DECLARES_METHOD → gui.battle_control.view_components.IViewComponentsController.stopControl (Runtime class dictionary)
- gui.battle_control.view_components.IViewComponentsController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.view_components.IViewComponentsCtrlListener — DECLARES_METHOD → gui.battle_control.view_components.IViewComponentsCtrlListener.detachedFromCtrl (Runtime class dictionary)
- gui.battle_control.view_components.IViewComponentsCtrlListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.view_components.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.battle_control.view_components.VIEW_COMPONENT_RULE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.view_components.ViewComponentsController — DECLARES_METHOD → gui.battle_control.view_components.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.view_components.ViewComponentsController — DECLARES_METHOD → gui.battle_control.view_components.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.view_components.ViewComponentsController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.view_components._ComponentsBridge — DECLARES_METHOD → gui.battle_control.view_components._ComponentsBridge._ComponentsBridge__getIndexByComponentID (Runtime class dictionary)
- gui.battle_control.view_components._ComponentsBridge — DECLARES_METHOD → gui.battle_control.view_components._ComponentsBridge.addViewComponent (Runtime class dictionary)
- gui.battle_control.view_components._ComponentsBridge — DECLARES_METHOD → gui.battle_control.view_components._ComponentsBridge.clear (Runtime class dictionary)
- gui.battle_control.view_components._ComponentsBridge — DECLARES_METHOD → gui.battle_control.view_components._ComponentsBridge.registerController (Runtime class dictionary)
- gui.battle_control.view_components._ComponentsBridge — DECLARES_METHOD → gui.battle_control.view_components._ComponentsBridge.registerControllers (Runtime class dictionary)
- gui.battle_control.view_components._ComponentsBridge — DECLARES_METHOD → gui.battle_control.view_components._ComponentsBridge.registerViewComponents (Runtime class dictionary)
- gui.battle_control.view_components._ComponentsBridge — DECLARES_METHOD → gui.battle_control.view_components._ComponentsBridge.removeViewComponent (Runtime class dictionary)
- gui.battle_control.view_components._ComponentsBridge — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.view_components.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.battle_control.view_components — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.view_components — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.view_components — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:19Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 30 relationships.
