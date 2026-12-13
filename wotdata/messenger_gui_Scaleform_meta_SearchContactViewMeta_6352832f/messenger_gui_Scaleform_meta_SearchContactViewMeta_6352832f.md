# messenger.gui.Scaleform.meta.SearchContactViewMeta runtime API

- Module: messenger.gui.Scaleform.meta.SearchContactViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:16Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.meta.SearchContactViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseContactView", 
    "SearchContactViewMeta"
  ]
}

### messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultInitData", 
    "_getInitDataObject", 
    "_populate", 
    "onCancel"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.BaseContactViewMeta.BaseContactViewMeta"
  ]
}

### messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView._getDefaultInitData

- Kind: method
- Signature: (self, mainLbl, btOkLbl, btnCancelLbl, btOkTooltip, btnCancelTooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView"
}

### messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView._getInitDataObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView"
}

### messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView"
}

### messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView.onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView"
}

### messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_getSearchDPS", 
    "as_setSearchDisabledS", 
    "as_setSearchResultTextS", 
    "search"
  ], 
  "bases": [
    "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView"
  ]
}

### messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta.as_getSearchDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta"
}

### messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta.as_setSearchDisabledS

- Kind: method
- Signature: (self, coolDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta"
}

### messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta.as_setSearchResultTextS

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta"
}

### messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta.search

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView — DECLARES_METHOD → messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView._getDefaultInitData (Runtime class dictionary)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView — DECLARES_METHOD → messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView._getInitDataObject (Runtime class dictionary)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView — DECLARES_METHOD → messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView — DECLARES_METHOD → messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView.onCancel (Runtime class dictionary)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.BaseContactView — INHERITS → messenger.gui.Scaleform.meta.BaseContactViewMeta.BaseContactViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta.as_getSearchDPS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta.as_setSearchDisabledS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta.as_setSearchResultTextS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta.search (Runtime class dictionary)
- messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta — INHERITS → messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:16Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
