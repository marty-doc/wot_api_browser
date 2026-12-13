# cgf_components.trigger_vse_component runtime API

- Module: cgf_components.trigger_vse_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:16Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### cgf_components.trigger_vse_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "Event", 
    "TriggerVSEComponent", 
    "TriggerVisualScriptComponentsSystem", 
    "VSEComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

### cgf_components.trigger_vse_component.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.trigger_vse_component.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.trigger_vse_component.ComponentProperty"
}

### cgf_components.trigger_vse_component.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.trigger_vse_component.ComponentProperty"
}

### cgf_components.trigger_vse_component.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.trigger_vse_component.ComponentProperty"
}

### cgf_components.trigger_vse_component.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.trigger_vse_component.ComponentProperty"
}

### cgf_components.trigger_vse_component.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.trigger_vse_component.ComponentProperty"
}

### cgf_components.trigger_vse_component.TriggerVSEComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "eventName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.trigger_vse_component.TriggerVisualScriptComponentsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Reactions", 
    "TriggerActivated", 
    "TriggerDeactivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.trigger_vse_component.TriggerVisualScriptComponentsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.trigger_vse_component.TriggerVisualScriptComponentsSystem"
}

### cgf_components.trigger_vse_component.VSEComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "context", 
    "setInputParameter", 
    "setOptionalInputParam", 
    "setVariables", 
    "start", 
    "stop", 
    "triggerEvent"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.trigger_vse_component.VSEComponent.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.trigger_vse_component.VSEComponent"
}

### cgf_components.trigger_vse_component.VSEComponent.setInputParameter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setInputParameter(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.trigger_vse_component.VSEComponent"
}

### cgf_components.trigger_vse_component.VSEComponent.setOptionalInputParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setOptionalInputParam(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.trigger_vse_component.VSEComponent"
}

### cgf_components.trigger_vse_component.VSEComponent.setVariables

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVariables(self: GenericComponents.VSEComponent, arg0: BW::ScriptDict) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.trigger_vse_component.VSEComponent"
}

### cgf_components.trigger_vse_component.VSEComponent.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: GenericComponents.VSEComponent) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.trigger_vse_component.VSEComponent"
}

### cgf_components.trigger_vse_component.VSEComponent.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: GenericComponents.VSEComponent) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.trigger_vse_component.VSEComponent"
}

### cgf_components.trigger_vse_component.VSEComponent.triggerEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

triggerEvent(self: GenericComponents.VSEComponent, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.trigger_vse_component.VSEComponent"
}

### cgf_components.trigger_vse_component.registerComponent

- Kind: function
- Signature: (cls)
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

- cgf_components.trigger_vse_component.ComponentProperty — DECLARES_METHOD → cgf_components.trigger_vse_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.trigger_vse_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.trigger_vse_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.trigger_vse_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.trigger_vse_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.trigger_vse_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.trigger_vse_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.trigger_vse_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.trigger_vse_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.trigger_vse_component.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.trigger_vse_component.TriggerVSEComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.trigger_vse_component.TriggerVisualScriptComponentsSystem — DECLARES_METHOD → cgf_components.trigger_vse_component.TriggerVisualScriptComponentsSystem.update (Runtime class dictionary)
- cgf_components.trigger_vse_component.TriggerVisualScriptComponentsSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.trigger_vse_component.VSEComponent — DECLARES_METHOD → cgf_components.trigger_vse_component.VSEComponent.setInputParameter (Runtime class dictionary)
- cgf_components.trigger_vse_component.VSEComponent — DECLARES_METHOD → cgf_components.trigger_vse_component.VSEComponent.setOptionalInputParam (Runtime class dictionary)
- cgf_components.trigger_vse_component.VSEComponent — DECLARES_METHOD → cgf_components.trigger_vse_component.VSEComponent.setVariables (Runtime class dictionary)
- cgf_components.trigger_vse_component.VSEComponent — DECLARES_METHOD → cgf_components.trigger_vse_component.VSEComponent.start (Runtime class dictionary)
- cgf_components.trigger_vse_component.VSEComponent — DECLARES_METHOD → cgf_components.trigger_vse_component.VSEComponent.stop (Runtime class dictionary)
- cgf_components.trigger_vse_component.VSEComponent — DECLARES_METHOD → cgf_components.trigger_vse_component.VSEComponent.triggerEvent (Runtime class dictionary)
- cgf_components.trigger_vse_component.VSEComponent — DECLARES_PROPERTY → cgf_components.trigger_vse_component.VSEComponent.context (Runtime property descriptor)
- cgf_components.trigger_vse_component.VSEComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.trigger_vse_component — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.trigger_vse_component — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:28Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 19 relationships.
