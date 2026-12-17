# cgf_components_common.managers.state_managers runtime API

- Module: cgf_components_common.managers.state_managers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:02Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### cgf_components_common.managers.state_managers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CGF", 
    "EHealthGradation", 
    "HealthComponent", 
    "HealthGradationComponent", 
    "IS_UNKNOWN", 
    "StateSwitcherComponent", 
    "StateSwitcherSystem", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "partial"
  ]
}

### cgf_components_common.managers.state_managers.EHealthGradation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  GREEN_ZONE

  RED_ZONE

  YELLOW_ZONE

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GREEN_ZONE", 
    "RED_ZONE", 
    "YELLOW_ZONE", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### cgf_components_common.managers.state_managers.EHealthGradation.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.managers.state_managers.EHealthGradation"
}

### cgf_components_common.managers.state_managers.HealthComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "health", 
    "maxHealth", 
    "set_health"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "cgf_components_common.state_components.HealthComponentDescriptor"
  ]
}

### cgf_components_common.managers.state_managers.HealthComponent.set_health

- Kind: method
- Signature: (self, oldHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.managers.state_managers.HealthComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HealthComponent.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components_common.managers.state_managers.HealthGradationComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getHealthZone"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components_common.managers.state_managers.HealthGradationComponent.getHealthZone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getHealthZone(self: GenericComponents.HealthGradationComponent, health: int = 0, maxHealth: int = 0) -> GenericComponents.EHealthGradation


Attributes JSON:
{
  "owner_class": "cgf_components_common.managers.state_managers.HealthGradationComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getHealthZone(self: GenericComponents.HealthGradationComponent, health: int = 0, maxHealth: int = 0) -> GenericComponents.EHealthGradation\n", 
    "kind": "native_callable"
  }
}

### cgf_components_common.managers.state_managers.IS_UNKNOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components_common.managers.state_managers.StateSwitcherComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CRITICAL_STATE", 
    "DAMAGED_STATE", 
    "NONE_STATE", 
    "NORMAL_STATE", 
    "getState", 
    "requestState"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components_common.managers.state_managers.StateSwitcherComponent.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getState(self: GenericComponents.StateSwitcherComponent) -> int


Attributes JSON:
{
  "owner_class": "cgf_components_common.managers.state_managers.StateSwitcherComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getState(self: GenericComponents.StateSwitcherComponent) -> int\n", 
    "kind": "native_callable"
  }
}

### cgf_components_common.managers.state_managers.StateSwitcherComponent.requestState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestState(self: GenericComponents.StateSwitcherComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "cgf_components_common.managers.state_managers.StateSwitcherComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestState(self: GenericComponents.StateSwitcherComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components_common.managers.state_managers.StateSwitcherSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "GradationAccess", 
    "Reactions", 
    "StateAccess", 
    "StateActivated", 
    "StateDeactivated", 
    "_StateSwitcherSystem__onHealthChanged", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components_common.managers.state_managers.StateSwitcherSystem._StateSwitcherSystem__onHealthChanged

- Kind: method
- Signature: (self, go, old, health, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.managers.state_managers.StateSwitcherSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "go", 
      "old", 
      "health", 
      "maxHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_components_common/managers/state_managers.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components_common.managers.state_managers.StateSwitcherSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.managers.state_managers.StateSwitcherSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_components_common/managers/state_managers.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components_common.managers.state_managers._logger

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

### cgf_components_common.managers.state_managers.partial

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

- cgf_components_common.managers.state_managers.EHealthGradation — DECLARES_PROPERTY → cgf_components_common.managers.state_managers.EHealthGradation.name (Runtime property descriptor)
- cgf_components_common.managers.state_managers.EHealthGradation — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- cgf_components_common.managers.state_managers.HealthComponent — DECLARES_METHOD → cgf_components_common.managers.state_managers.HealthComponent.set_health (Runtime class dictionary)
- cgf_components_common.managers.state_managers.HealthComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- cgf_components_common.managers.state_managers.HealthComponent — INHERITS → cgf_components_common.state_components.HealthComponentDescriptor (Runtime class __bases__)
- cgf_components_common.managers.state_managers.HealthGradationComponent — DECLARES_METHOD → cgf_components_common.managers.state_managers.HealthGradationComponent.getHealthZone (Runtime class dictionary)
- cgf_components_common.managers.state_managers.HealthGradationComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components_common.managers.state_managers.StateSwitcherComponent — DECLARES_METHOD → cgf_components_common.managers.state_managers.StateSwitcherComponent.getState (Runtime class dictionary)
- cgf_components_common.managers.state_managers.StateSwitcherComponent — DECLARES_METHOD → cgf_components_common.managers.state_managers.StateSwitcherComponent.requestState (Runtime class dictionary)
- cgf_components_common.managers.state_managers.StateSwitcherComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components_common.managers.state_managers.StateSwitcherSystem — DECLARES_METHOD → cgf_components_common.managers.state_managers.StateSwitcherSystem._StateSwitcherSystem__onHealthChanged (Runtime class dictionary)
- cgf_components_common.managers.state_managers.StateSwitcherSystem — DECLARES_METHOD → cgf_components_common.managers.state_managers.StateSwitcherSystem.update (Runtime class dictionary)
- cgf_components_common.managers.state_managers.StateSwitcherSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components_common.managers.state_managers.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.managers.state_managers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components_common.managers.state_managers — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components_common.managers.state_managers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:02Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 17 relationships.
