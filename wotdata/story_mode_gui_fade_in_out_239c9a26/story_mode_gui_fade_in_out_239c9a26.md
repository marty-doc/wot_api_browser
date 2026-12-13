# story_mode.gui.fade_in_out runtime API

- Module: story_mode.gui.fade_in_out
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:27Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### story_mode.gui.fade_in_out

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AsyncReturn", 
    "CloseConfirmatorsHelper", 
    "IStoryModeFadingController", 
    "UseFading", 
    "UseHeaderNavigationImpossible", 
    "UseStoryModeFading", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "forwardAsFuture", 
    "logging", 
    "wg_async", 
    "wg_await", 
    "wraps"
  ]
}

### story_mode.gui.fade_in_out.AsyncReturn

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

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_CloseConfirmatorsHelper__closeConfirmator", 
    "_CloseConfirmatorsHelper__confirmEvent", 
    "_CloseConfirmatorsHelper__confirmHeaderNavigation", 
    "_CloseConfirmatorsHelper__confirmPlatoonCreation", 
    "_addPlatoonCreationConfirmator", 
    "_deletePlatoonCreationConfirmator", 
    "_lobbyContext", 
    "getRestrictedEvents", 
    "getRestrictedGuiImplViews", 
    "getRestrictedSfViews", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmHeaderNavigation

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmPlatoonCreation

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper._addPlatoonCreationConfirmator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper._deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper.getRestrictedEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper.getRestrictedGuiImplViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper.getRestrictedSfViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper.start

- Kind: method
- Signature: (self, closeConfirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

### story_mode.gui.fade_in_out.CloseConfirmatorsHelper.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.fade_in_out.CloseConfirmatorsHelper"
}

### story_mode.gui.fade_in_out.IStoryModeFadingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "hide", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### story_mode.gui.fade_in_out.IStoryModeFadingController.hide

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.fade_in_out.IStoryModeFadingController"
}

### story_mode.gui.fade_in_out.IStoryModeFadingController.show

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.fade_in_out.IStoryModeFadingController"
}

### story_mode.gui.fade_in_out.UseFading

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_callback", 
    "_currentFunctions", 
    "_fadeManager", 
    "_hide", 
    "_layer", 
    "_show", 
    "_waitForLayoutReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.fade_in_out.UseHeaderNavigationImpossible

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.fade_in_out.UseStoryModeFading

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_fadeManager"
  ], 
  "bases": [
    "gui.impl.common.fade_manager.UseFading"
  ]
}

### story_mode.gui.fade_in_out._logger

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

### story_mode.gui.fade_in_out.forwardAsFuture

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.fade_in_out.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.fade_in_out.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.fade_in_out.wraps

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

- story_mode.gui.fade_in_out.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper — DECLARES_METHOD → story_mode.gui.fade_in_out.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmEvent (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper — DECLARES_METHOD → story_mode.gui.fade_in_out.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmHeaderNavigation (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper — DECLARES_METHOD → story_mode.gui.fade_in_out.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmPlatoonCreation (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper — DECLARES_METHOD → story_mode.gui.fade_in_out.CloseConfirmatorsHelper._addPlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper — DECLARES_METHOD → story_mode.gui.fade_in_out.CloseConfirmatorsHelper._deletePlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper — DECLARES_METHOD → story_mode.gui.fade_in_out.CloseConfirmatorsHelper.getRestrictedEvents (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper — DECLARES_METHOD → story_mode.gui.fade_in_out.CloseConfirmatorsHelper.getRestrictedGuiImplViews (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper — DECLARES_METHOD → story_mode.gui.fade_in_out.CloseConfirmatorsHelper.getRestrictedSfViews (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper — DECLARES_METHOD → story_mode.gui.fade_in_out.CloseConfirmatorsHelper.start (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper — DECLARES_METHOD → story_mode.gui.fade_in_out.CloseConfirmatorsHelper.stop (Runtime class dictionary)
- story_mode.gui.fade_in_out.CloseConfirmatorsHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.fade_in_out.IStoryModeFadingController — DECLARES_METHOD → story_mode.gui.fade_in_out.IStoryModeFadingController.hide (Runtime class dictionary)
- story_mode.gui.fade_in_out.IStoryModeFadingController — DECLARES_METHOD → story_mode.gui.fade_in_out.IStoryModeFadingController.show (Runtime class dictionary)
- story_mode.gui.fade_in_out.IStoryModeFadingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.fade_in_out.UseFading — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.fade_in_out.UseHeaderNavigationImpossible — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.fade_in_out.UseStoryModeFading — INHERITS → gui.impl.common.fade_manager.UseFading (Runtime class __bases__)
- story_mode.gui.fade_in_out — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- story_mode.gui.fade_in_out — IMPORTS → helpers.dependency (Runtime module namespace reference)
- story_mode.gui.fade_in_out — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:27Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 21 relationships.
