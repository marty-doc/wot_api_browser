# gui.impl.lobby.account_dashboard.features.base runtime API

- Module: gui.impl.lobby.account_dashboard.features.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:53:13Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.impl.lobby.account_dashboard.features.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FeatureItem", 
    "typing"
  ]
}

### gui.impl.lobby.account_dashboard.features.base.FeatureItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_fillModel", 
    "createPopOverContent", 
    "createToolTipContent", 
    "fill", 
    "finalize", 
    "getViewModel", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.account_dashboard.features.base.FeatureItem._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.base.FeatureItem.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.base.FeatureItem.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.base.FeatureItem.fill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.base.FeatureItem.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.base.FeatureItem.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.base.FeatureItem.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.account_dashboard.features.base.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.base.FeatureItem._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.base.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.base.FeatureItem.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.base.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.base.FeatureItem.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.base.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.base.FeatureItem.fill (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.base.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.base.FeatureItem.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.base.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.base.FeatureItem.getViewModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.base.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.base.FeatureItem.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.base.FeatureItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.base — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:53:13Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 9 relationships.
