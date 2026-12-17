# LightComponents runtime API

- Module: LightComponents
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:29Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### LightComponents

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "OmniLightComponent"
  ]
}

### LightComponents.OmniLightComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "updateOuterRadius"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### LightComponents.OmniLightComponent.updateOuterRadius

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

updateOuterRadius(self: LightComponents.OmniLightComponent, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "LightComponents.OmniLightComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "updateOuterRadius(self: LightComponents.OmniLightComponent, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- LightComponents.OmniLightComponent — DECLARES_METHOD → LightComponents.OmniLightComponent.updateOuterRadius (Runtime class dictionary)
- LightComponents.OmniLightComponent — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:29Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
