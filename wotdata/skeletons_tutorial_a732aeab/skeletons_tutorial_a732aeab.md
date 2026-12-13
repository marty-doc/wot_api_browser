# skeletons.tutorial runtime API

- Module: skeletons.tutorial
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:06Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### skeletons.tutorial

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IGuiController", 
    "ITutorialLoader", 
    "absolute_import", 
    "typing"
  ]
}

### skeletons.tutorial.IGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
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
    "__builtin__.object"
  ]
}

### skeletons.tutorial.IGuiController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.IGuiController"
}

### skeletons.tutorial.IGuiController.clearTriggers

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.IGuiController"
}

### skeletons.tutorial.IGuiController.closeInteractiveHint

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.IGuiController"
}

### skeletons.tutorial.IGuiController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.IGuiController"
}

### skeletons.tutorial.IGuiController.getFoundComponentsIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.IGuiController"
}

### skeletons.tutorial.IGuiController.getViewTutorialID

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.IGuiController"
}

### skeletons.tutorial.IGuiController.init

- Kind: method
- Signature: (self, guiProviders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.IGuiController"
}

### skeletons.tutorial.IGuiController.playComponentAnimation

- Kind: method
- Signature: (self, componentID, animType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.IGuiController"
}

### skeletons.tutorial.IGuiController.setComponentProps

- Kind: method
- Signature: (self, componentID, props)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.IGuiController"
}

### skeletons.tutorial.IGuiController.setCriteria

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.IGuiController"
}

### skeletons.tutorial.IGuiController.setHintsWithClientTriggers

- Kind: method
- Signature: (self, clientTriggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.IGuiController"
}

### skeletons.tutorial.IGuiController.setTriggers

- Kind: method
- Signature: (self, componentID, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.IGuiController"
}

### skeletons.tutorial.IGuiController.setViewCriteria

- Kind: method
- Signature: (self, componentID, viewUniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.IGuiController"
}

### skeletons.tutorial.IGuiController.setup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.IGuiController"
}

### skeletons.tutorial.IGuiController.setupViewContextHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.IGuiController"
}

### skeletons.tutorial.IGuiController.showInteractiveHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.IGuiController"
}

### skeletons.tutorial.IGuiController.stopComponentAnimation

- Kind: method
- Signature: (self, componentID, animType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.IGuiController"
}

### skeletons.tutorial.ITutorialLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### skeletons.tutorial.ITutorialLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

### skeletons.tutorial.ITutorialLoader.gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

### skeletons.tutorial.ITutorialLoader.hintsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

### skeletons.tutorial.ITutorialLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

### skeletons.tutorial.ITutorialLoader.isRunning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

### skeletons.tutorial.ITutorialLoader.isTutorialStopped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

### skeletons.tutorial.ITutorialLoader.refuse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

### skeletons.tutorial.ITutorialLoader.run

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

### skeletons.tutorial.ITutorialLoader.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

### skeletons.tutorial.ITutorialLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

### skeletons.tutorial.ITutorialLoader.tutorialID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.tutorial.ITutorialLoader"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.tutorial.IGuiController — DECLARES_METHOD → skeletons.tutorial.IGuiController.clear (Runtime class dictionary)
- skeletons.tutorial.IGuiController — DECLARES_METHOD → skeletons.tutorial.IGuiController.clearTriggers (Runtime class dictionary)
- skeletons.tutorial.IGuiController — DECLARES_METHOD → skeletons.tutorial.IGuiController.closeInteractiveHint (Runtime class dictionary)
- skeletons.tutorial.IGuiController — DECLARES_METHOD → skeletons.tutorial.IGuiController.fini (Runtime class dictionary)
- skeletons.tutorial.IGuiController — DECLARES_METHOD → skeletons.tutorial.IGuiController.getFoundComponentsIDs (Runtime class dictionary)
- skeletons.tutorial.IGuiController — DECLARES_METHOD → skeletons.tutorial.IGuiController.getViewTutorialID (Runtime class dictionary)
- skeletons.tutorial.IGuiController — DECLARES_METHOD → skeletons.tutorial.IGuiController.init (Runtime class dictionary)
- skeletons.tutorial.IGuiController — DECLARES_METHOD → skeletons.tutorial.IGuiController.playComponentAnimation (Runtime class dictionary)
- skeletons.tutorial.IGuiController — DECLARES_METHOD → skeletons.tutorial.IGuiController.setComponentProps (Runtime class dictionary)
- skeletons.tutorial.IGuiController — DECLARES_METHOD → skeletons.tutorial.IGuiController.setCriteria (Runtime class dictionary)
- skeletons.tutorial.IGuiController — DECLARES_METHOD → skeletons.tutorial.IGuiController.setHintsWithClientTriggers (Runtime class dictionary)
- skeletons.tutorial.IGuiController — DECLARES_METHOD → skeletons.tutorial.IGuiController.setTriggers (Runtime class dictionary)
- skeletons.tutorial.IGuiController — DECLARES_METHOD → skeletons.tutorial.IGuiController.setViewCriteria (Runtime class dictionary)
- skeletons.tutorial.IGuiController — DECLARES_METHOD → skeletons.tutorial.IGuiController.setup (Runtime class dictionary)
- skeletons.tutorial.IGuiController — DECLARES_METHOD → skeletons.tutorial.IGuiController.setupViewContextHints (Runtime class dictionary)
- skeletons.tutorial.IGuiController — DECLARES_METHOD → skeletons.tutorial.IGuiController.showInteractiveHint (Runtime class dictionary)
- skeletons.tutorial.IGuiController — DECLARES_METHOD → skeletons.tutorial.IGuiController.stopComponentAnimation (Runtime class dictionary)
- skeletons.tutorial.IGuiController — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.tutorial.ITutorialLoader — DECLARES_METHOD → skeletons.tutorial.ITutorialLoader.fini (Runtime class dictionary)
- skeletons.tutorial.ITutorialLoader — DECLARES_METHOD → skeletons.tutorial.ITutorialLoader.init (Runtime class dictionary)
- skeletons.tutorial.ITutorialLoader — DECLARES_METHOD → skeletons.tutorial.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- skeletons.tutorial.ITutorialLoader — DECLARES_METHOD → skeletons.tutorial.ITutorialLoader.refuse (Runtime class dictionary)
- skeletons.tutorial.ITutorialLoader — DECLARES_METHOD → skeletons.tutorial.ITutorialLoader.run (Runtime class dictionary)
- skeletons.tutorial.ITutorialLoader — DECLARES_METHOD → skeletons.tutorial.ITutorialLoader.stop (Runtime class dictionary)
- skeletons.tutorial.ITutorialLoader — DECLARES_PROPERTY → skeletons.tutorial.ITutorialLoader.gui (Runtime property descriptor)
- skeletons.tutorial.ITutorialLoader — DECLARES_PROPERTY → skeletons.tutorial.ITutorialLoader.hintsManager (Runtime property descriptor)
- skeletons.tutorial.ITutorialLoader — DECLARES_PROPERTY → skeletons.tutorial.ITutorialLoader.isRunning (Runtime property descriptor)
- skeletons.tutorial.ITutorialLoader — DECLARES_PROPERTY → skeletons.tutorial.ITutorialLoader.tutorial (Runtime property descriptor)
- skeletons.tutorial.ITutorialLoader — DECLARES_PROPERTY → skeletons.tutorial.ITutorialLoader.tutorialID (Runtime property descriptor)
- skeletons.tutorial.ITutorialLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.tutorial — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:06Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 31 relationships.
