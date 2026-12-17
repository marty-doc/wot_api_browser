# vehicles.mechanics.mechanic_logging.mechanic_input_logger runtime API

- Module: vehicles.mechanics.mechanic_logging.mechanic_input_logger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:50Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_logging.mechanic_input_logger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "ContainersListener", 
    "IComponentLifeCycleListenerLogic", 
    "Input", 
    "InputLayer", 
    "InputLogActions", 
    "InputTriggerPressed", 
    "KeyInputAction", 
    "MechanicInputLogger", 
    "MetricsLogger", 
    "TriggerEvent", 
    "_MECHANIC_INPUT_LOGGING_FEATURE_NAME", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "eventHandler", 
    "json", 
    "logging", 
    "noexcept", 
    "partial", 
    "typing", 
    "weakref"
  ]
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "events", 
      "raiseException"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "onComponentAppearanceReady", 
    "onComponentAppearanceReset", 
    "onComponentAvatarReady", 
    "onComponentDestroyed", 
    "onComponentParamsCollected"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentAppearanceReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentAppearanceReset

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentAvatarReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentParamsCollected

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  AVATAR_INPUT_LAYER

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AVATAR_INPUT_LAYER", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLayer.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLayer"
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "TRIGGERED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputTriggerPressed

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Input.InputTrigger"
  ]
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "bindEventReaction", 
    "setPredicate", 
    "unbindEventReaction"
  ], 
  "bases": [
    "Input.InputAction"
  ]
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction.bindEventReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

bindEventReaction(self: Input.KeyInputAction, triggerEvent: Input.TriggerEvent, reaction: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "bindEventReaction(self: Input.KeyInputAction, triggerEvent: Input.TriggerEvent, reaction: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction.setPredicate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPredicate(self: Input.KeyInputAction, predicate: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPredicate(self: Input.KeyInputAction, predicate: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction.unbindEventReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

unbindEventReaction(self: Input.KeyInputAction, triggerEvent: Input.TriggerEvent) -> None


Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "unbindEventReaction(self: Input.KeyInputAction, triggerEvent: Input.TriggerEvent) -> None\n", 
    "kind": "native_callable"
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_INPUT_PROFILE_NAME", 
    "destroy", 
    "log", 
    "onComponentDestroyed", 
    "start"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_logging/mechanic_input_logger.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger.log

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger.onComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_logging/mechanic_input_logger.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_logging/mechanic_input_logger.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel", 
      "timeLimit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20", 
      "0.0"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.TriggerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  Started

  Canceled

  Completed

  OnProcess

  Triggered

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Canceled", 
    "Completed", 
    "OnProcess", 
    "Started", 
    "Triggered", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.TriggerEvent.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.TriggerEvent"
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger._MECHANIC_INPUT_LOGGING_FEATURE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger._logger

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

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/events_handler.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.noexcept

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener.subscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener — INHERITS → events_handler.EventsHandler (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentAppearanceReady (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentAppearanceReset (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentAvatarReady (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentParamsCollected (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLayer — DECLARES_PROPERTY → vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLayer.name (Runtime property descriptor)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLayer — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLogActions — INHERITS → __builtin__.str (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLogActions — INHERITS → enum.Enum (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputTriggerPressed — INHERITS → Input.InputTrigger (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction.bindEventReaction (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction.setPredicate (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction.unbindEventReaction (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction — INHERITS → Input.InputAction (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger.log (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger.onComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger.start (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger — INHERITS → events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger.log (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger.logOnce (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger.stopAction (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.TriggerEvent — DECLARES_PROPERTY → vehicles.mechanics.mechanic_logging.mechanic_input_logger.TriggerEvent.name (Runtime property descriptor)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.TriggerEvent — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger — IMPORTS → Input (Runtime module namespace reference)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger — IMPORTS → constants (Runtime module namespace reference)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger — IMPORTS → json (Runtime module namespace reference)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger — IMPORTS → logging (Runtime module namespace reference)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger — IMPORTS → typing (Runtime module namespace reference)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:50Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 40 relationships.
