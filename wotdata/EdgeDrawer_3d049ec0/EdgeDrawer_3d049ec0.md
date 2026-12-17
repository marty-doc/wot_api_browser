# EdgeDrawer runtime API

- Module: EdgeDrawer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:25Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### EdgeDrawer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "EdgeHighlightComponent", 
    "ExcludeHighlightComponent", 
    "HighlightCollisionComponent"
  ]
}

### EdgeDrawer.EdgeHighlightComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "colorIndex", 
    "drawMode", 
    "isFilled", 
    "playersTank"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### EdgeDrawer.EdgeHighlightComponent.colorIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EdgeDrawer.EdgeHighlightComponent"
}

### EdgeDrawer.EdgeHighlightComponent.drawMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EdgeDrawer.EdgeHighlightComponent"
}

### EdgeDrawer.EdgeHighlightComponent.isFilled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EdgeDrawer.EdgeHighlightComponent"
}

### EdgeDrawer.EdgeHighlightComponent.playersTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EdgeDrawer.EdgeHighlightComponent"
}

### EdgeDrawer.ExcludeHighlightComponent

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

### EdgeDrawer.HighlightCollisionComponent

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- EdgeDrawer.EdgeHighlightComponent — DECLARES_PROPERTY → EdgeDrawer.EdgeHighlightComponent.colorIndex (Runtime property descriptor)
- EdgeDrawer.EdgeHighlightComponent — DECLARES_PROPERTY → EdgeDrawer.EdgeHighlightComponent.drawMode (Runtime property descriptor)
- EdgeDrawer.EdgeHighlightComponent — DECLARES_PROPERTY → EdgeDrawer.EdgeHighlightComponent.isFilled (Runtime property descriptor)
- EdgeDrawer.EdgeHighlightComponent — DECLARES_PROPERTY → EdgeDrawer.EdgeHighlightComponent.playersTank (Runtime property descriptor)
- EdgeDrawer.EdgeHighlightComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- EdgeDrawer.ExcludeHighlightComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- EdgeDrawer.HighlightCollisionComponent — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:25Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
