# comp7.gui.impl.lobby.hangar.meta_tab_state runtime API

- Module: comp7.gui.impl.lobby.hangar.meta_tab_state
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:18Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.hangar.meta_tab_state

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "IMetaTabState", 
    "absolute_import"
  ]
}

### comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "tabId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState.tabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:18Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
