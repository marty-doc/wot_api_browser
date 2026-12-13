# UIComponents runtime API

- Module: UIComponents
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:04Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### UIComponents

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "GamefaceMarkerComponent", 
    "GamefaceMarkerComponentSystem", 
    "MinimapChangerComponent"
  ]
}

### UIComponents.GamefaceMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "viewKey", 
    "viewName", 
    "viewPath", 
    "visibleDistance", 
    "windowID"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### UIComponents.GamefaceMarkerComponent.viewKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "UIComponents.GamefaceMarkerComponent"
}

### UIComponents.GamefaceMarkerComponent.viewName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "UIComponents.GamefaceMarkerComponent"
}

### UIComponents.GamefaceMarkerComponent.viewPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "UIComponents.GamefaceMarkerComponent"
}

### UIComponents.GamefaceMarkerComponent.visibleDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "UIComponents.GamefaceMarkerComponent"
}

### UIComponents.GamefaceMarkerComponent.windowID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "UIComponents.GamefaceMarkerComponent"
}

### UIComponents.GamefaceMarkerComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.ISystem"
  ]
}

### UIComponents.MinimapChangerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "layerId"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### UIComponents.MinimapChangerComponent.layerId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "UIComponents.MinimapChangerComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- UIComponents.GamefaceMarkerComponentSystem — INHERITS → CGF.ISystem (Runtime class __bases__)
- UIComponents.GamefaceMarkerComponent — DECLARES_PROPERTY → UIComponents.GamefaceMarkerComponent.viewKey (Runtime property descriptor)
- UIComponents.GamefaceMarkerComponent — DECLARES_PROPERTY → UIComponents.GamefaceMarkerComponent.viewName (Runtime property descriptor)
- UIComponents.GamefaceMarkerComponent — DECLARES_PROPERTY → UIComponents.GamefaceMarkerComponent.viewPath (Runtime property descriptor)
- UIComponents.GamefaceMarkerComponent — DECLARES_PROPERTY → UIComponents.GamefaceMarkerComponent.visibleDistance (Runtime property descriptor)
- UIComponents.GamefaceMarkerComponent — DECLARES_PROPERTY → UIComponents.GamefaceMarkerComponent.windowID (Runtime property descriptor)
- UIComponents.GamefaceMarkerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- UIComponents.MinimapChangerComponent — DECLARES_PROPERTY → UIComponents.MinimapChangerComponent.layerId (Runtime property descriptor)
- UIComponents.MinimapChangerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:04Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
