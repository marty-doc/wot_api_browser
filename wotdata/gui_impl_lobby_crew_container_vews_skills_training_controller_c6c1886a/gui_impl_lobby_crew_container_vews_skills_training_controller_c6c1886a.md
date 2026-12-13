# gui.impl.lobby.crew.container_vews.skills_training.controller runtime API

- Module: gui.impl.lobby.crew.container_vews.skills_training.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:56:08Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.skills_training.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AsyncReturn", 
    "BigWorld", 
    "InteractionController", 
    "MAX_SKILL_LEVEL", 
    "NO_TANKMAN", 
    "SingleDialogResult", 
    "SkillsTrainingComponentViewEvents", 
    "SkillsTrainingInteractionController", 
    "factory", 
    "showChangeCrewMember", 
    "showSkillsTrainingConfirmDialog", 
    "skills_constants", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_getEvents", 
    "_getEventsProvider", 
    "context", 
    "eventsProvider", 
    "itemsCache", 
    "refresh", 
    "subscribe", 
    "unsubscribe", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController._getEventsProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController.eventsProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController.view

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.NO_TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SingleDialogResult(busy, result)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "busy", 
    "result"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SingleDialogResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SingleDialogResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult.busy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult.result

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingComponentViewEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.container_views.base.events.ComponentEventsBase"
  ]
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_SkillsTrainingInteractionController__clearSelection", 
    "_SkillsTrainingInteractionController__showConfirm", 
    "_SkillsTrainingInteractionController__train", 
    "_getEvents", 
    "_getEventsProvider", 
    "_onCancel", 
    "_onClose", 
    "_onSkillClick", 
    "_onSkillHover", 
    "_onSkillOut", 
    "_onTrain", 
    "onChangeTankman"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.controllers.InteractionController"
  ]
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._SkillsTrainingInteractionController__clearSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._SkillsTrainingInteractionController__showConfirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._SkillsTrainingInteractionController__train

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._getEventsProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._onClose

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._onSkillClick

- Kind: method
- Signature: (self, skillId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._onSkillHover

- Kind: method
- Signature: (self, skillId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._onSkillOut

- Kind: method
- Signature: (self, skillId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._onTrain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController.onChangeTankman

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController"
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.showChangeCrewMember

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.showSkillsTrainingConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.container_vews.skills_training.controller.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.container_vews.skills_training.controller.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController.refresh (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController.subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController.context (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController.eventsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController.view (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.controller.InteractionController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult._asdict (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult._make (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult._replace (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult.busy (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult.result (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SingleDialogResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingComponentViewEvents — INHERITS → gui.impl.lobby.container_views.base.events.ComponentEventsBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._SkillsTrainingInteractionController__clearSelection (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._SkillsTrainingInteractionController__showConfirm (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._SkillsTrainingInteractionController__train (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._onCancel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._onClose (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._onSkillClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._onSkillHover (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._onSkillOut (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController._onTrain (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.controller.SkillsTrainingInteractionController — INHERITS → gui.impl.lobby.container_views.base.controllers.InteractionController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.skills_training.controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.skills_training.controller — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.skills_training.controller — IMPORTS → items.components.skills_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:56:08Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 33 relationships.
