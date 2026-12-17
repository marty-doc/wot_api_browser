# Triggers runtime API

- Module: Triggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:41Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### Triggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AreaTriggerComponent", 
    "AreaTriggerTarget", 
    "CylinderAreaComponent", 
    "PrismAreaComponent", 
    "SquareAreaComponent", 
    "TimeTriggerComponent"
  ]
}

### Triggers.AreaTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addEnterReaction", 
    "addExitReaction", 
    "addFilter", 
    "getObjectsInProximity", 
    "removeEnterReaction", 
    "removeExitReaction"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Triggers.AreaTriggerComponent.addEnterReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addEnterReaction(self: Triggers.AreaTriggerComponent, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "Triggers.AreaTriggerComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addEnterReaction(self: Triggers.AreaTriggerComponent, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### Triggers.AreaTriggerComponent.addExitReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addExitReaction(self: Triggers.AreaTriggerComponent, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "Triggers.AreaTriggerComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addExitReaction(self: Triggers.AreaTriggerComponent, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### Triggers.AreaTriggerComponent.addFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addFilter(self: Triggers.AreaTriggerComponent, filter: BW::ScriptObject, dynamic: bool = False) -> None


Attributes JSON:
{
  "owner_class": "Triggers.AreaTriggerComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addFilter(self: Triggers.AreaTriggerComponent, filter: BW::ScriptObject, dynamic: bool = False) -> None\n", 
    "kind": "native_callable"
  }
}

### Triggers.AreaTriggerComponent.getObjectsInProximity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Triggers.AreaTriggerComponent"
}

### Triggers.AreaTriggerComponent.removeEnterReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeEnterReaction(self: Triggers.AreaTriggerComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "Triggers.AreaTriggerComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeEnterReaction(self: Triggers.AreaTriggerComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### Triggers.AreaTriggerComponent.removeExitReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeExitReaction(self: Triggers.AreaTriggerComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "Triggers.AreaTriggerComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeExitReaction(self: Triggers.AreaTriggerComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### Triggers.AreaTriggerTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Triggers.CylinderAreaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "height", 
    "radius"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Triggers.CylinderAreaComponent.height

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Triggers.CylinderAreaComponent"
}

### Triggers.CylinderAreaComponent.radius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Triggers.CylinderAreaComponent"
}

### Triggers.PrismAreaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "curvature", 
    "douglasPeuckerEps", 
    "height", 
    "points", 
    "tesselationStep"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Triggers.PrismAreaComponent.curvature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Triggers.PrismAreaComponent"
}

### Triggers.PrismAreaComponent.douglasPeuckerEps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Triggers.PrismAreaComponent"
}

### Triggers.PrismAreaComponent.height

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Triggers.PrismAreaComponent"
}

### Triggers.PrismAreaComponent.points

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Triggers.PrismAreaComponent"
}

### Triggers.PrismAreaComponent.tesselationStep

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Triggers.PrismAreaComponent"
}

### Triggers.SquareAreaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "maxBounds", 
    "minBounds"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Triggers.SquareAreaComponent.maxBounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Triggers.SquareAreaComponent"
}

### Triggers.SquareAreaComponent.minBounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Triggers.SquareAreaComponent"
}

### Triggers.TimeTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addFireReaction", 
    "counter", 
    "removeFireReaction", 
    "reset"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Triggers.TimeTriggerComponent.addFireReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addFireReaction(self: Triggers.TimeTriggerComponent, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "Triggers.TimeTriggerComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addFireReaction(self: Triggers.TimeTriggerComponent, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### Triggers.TimeTriggerComponent.counter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Triggers.TimeTriggerComponent"
}

### Triggers.TimeTriggerComponent.removeFireReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeFireReaction(self: Triggers.TimeTriggerComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "Triggers.TimeTriggerComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeFireReaction(self: Triggers.TimeTriggerComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### Triggers.TimeTriggerComponent.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: Triggers.TimeTriggerComponent, delta: float, count: int = 1) -> None


Attributes JSON:
{
  "owner_class": "Triggers.TimeTriggerComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: Triggers.TimeTriggerComponent, delta: float, count: int = 1) -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Triggers.AreaTriggerComponent — DECLARES_METHOD → Triggers.AreaTriggerComponent.addEnterReaction (Runtime class dictionary)
- Triggers.AreaTriggerComponent — DECLARES_METHOD → Triggers.AreaTriggerComponent.addExitReaction (Runtime class dictionary)
- Triggers.AreaTriggerComponent — DECLARES_METHOD → Triggers.AreaTriggerComponent.addFilter (Runtime class dictionary)
- Triggers.AreaTriggerComponent — DECLARES_METHOD → Triggers.AreaTriggerComponent.removeEnterReaction (Runtime class dictionary)
- Triggers.AreaTriggerComponent — DECLARES_METHOD → Triggers.AreaTriggerComponent.removeExitReaction (Runtime class dictionary)
- Triggers.AreaTriggerComponent — DECLARES_PROPERTY → Triggers.AreaTriggerComponent.getObjectsInProximity (Runtime property descriptor)
- Triggers.AreaTriggerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Triggers.AreaTriggerTarget — INHERITS → CGF.IComponent (Runtime class __bases__)
- Triggers.CylinderAreaComponent — DECLARES_PROPERTY → Triggers.CylinderAreaComponent.height (Runtime property descriptor)
- Triggers.CylinderAreaComponent — DECLARES_PROPERTY → Triggers.CylinderAreaComponent.radius (Runtime property descriptor)
- Triggers.CylinderAreaComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Triggers.PrismAreaComponent — DECLARES_PROPERTY → Triggers.PrismAreaComponent.curvature (Runtime property descriptor)
- Triggers.PrismAreaComponent — DECLARES_PROPERTY → Triggers.PrismAreaComponent.douglasPeuckerEps (Runtime property descriptor)
- Triggers.PrismAreaComponent — DECLARES_PROPERTY → Triggers.PrismAreaComponent.height (Runtime property descriptor)
- Triggers.PrismAreaComponent — DECLARES_PROPERTY → Triggers.PrismAreaComponent.points (Runtime property descriptor)
- Triggers.PrismAreaComponent — DECLARES_PROPERTY → Triggers.PrismAreaComponent.tesselationStep (Runtime property descriptor)
- Triggers.PrismAreaComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Triggers.SquareAreaComponent — DECLARES_PROPERTY → Triggers.SquareAreaComponent.maxBounds (Runtime property descriptor)
- Triggers.SquareAreaComponent — DECLARES_PROPERTY → Triggers.SquareAreaComponent.minBounds (Runtime property descriptor)
- Triggers.SquareAreaComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Triggers.TimeTriggerComponent — DECLARES_METHOD → Triggers.TimeTriggerComponent.addFireReaction (Runtime class dictionary)
- Triggers.TimeTriggerComponent — DECLARES_METHOD → Triggers.TimeTriggerComponent.removeFireReaction (Runtime class dictionary)
- Triggers.TimeTriggerComponent — DECLARES_METHOD → Triggers.TimeTriggerComponent.reset (Runtime class dictionary)
- Triggers.TimeTriggerComponent — DECLARES_PROPERTY → Triggers.TimeTriggerComponent.counter (Runtime property descriptor)
- Triggers.TimeTriggerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:41Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.
