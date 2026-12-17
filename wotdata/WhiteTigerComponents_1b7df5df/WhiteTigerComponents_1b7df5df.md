# WhiteTigerComponents runtime API

- Module: WhiteTigerComponents
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:56Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### WhiteTigerComponents

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "WTAlwaysVisibleComponent", 
    "WTCaptureLightningFilterComponent", 
    "WTGeneratorAreaTargetComponent", 
    "WTGeneratorProgressComponent", 
    "WTGunReloadedComponent", 
    "WTHealthComponent"
  ]
}

### WhiteTigerComponents.WTAlwaysVisibleComponent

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

### WhiteTigerComponents.WTCaptureLightningFilterComponent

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

### WhiteTigerComponents.WTGeneratorAreaTargetComponent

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

### WhiteTigerComponents.WTGeneratorProgressComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### WhiteTigerComponents.WTGeneratorProgressComponent.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WhiteTigerComponents.WTGeneratorProgressComponent"
}

### WhiteTigerComponents.WTGeneratorProgressComponent.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WhiteTigerComponents.WTGeneratorProgressComponent"
}

### WhiteTigerComponents.WTGunReloadedComponent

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

### WhiteTigerComponents.WTHealthComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "current", 
    "max"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### WhiteTigerComponents.WTHealthComponent.current

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WhiteTigerComponents.WTHealthComponent"
}

### WhiteTigerComponents.WTHealthComponent.max

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WhiteTigerComponents.WTHealthComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- WhiteTigerComponents.WTAlwaysVisibleComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- WhiteTigerComponents.WTCaptureLightningFilterComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- WhiteTigerComponents.WTGeneratorAreaTargetComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- WhiteTigerComponents.WTGeneratorProgressComponent — DECLARES_PROPERTY → WhiteTigerComponents.WTGeneratorProgressComponent.progress (Runtime property descriptor)
- WhiteTigerComponents.WTGeneratorProgressComponent — DECLARES_PROPERTY → WhiteTigerComponents.WTGeneratorProgressComponent.timeLeft (Runtime property descriptor)
- WhiteTigerComponents.WTGeneratorProgressComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- WhiteTigerComponents.WTGunReloadedComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- WhiteTigerComponents.WTHealthComponent — DECLARES_PROPERTY → WhiteTigerComponents.WTHealthComponent.current (Runtime property descriptor)
- WhiteTigerComponents.WTHealthComponent — DECLARES_PROPERTY → WhiteTigerComponents.WTHealthComponent.max (Runtime property descriptor)
- WhiteTigerComponents.WTHealthComponent — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:56Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
