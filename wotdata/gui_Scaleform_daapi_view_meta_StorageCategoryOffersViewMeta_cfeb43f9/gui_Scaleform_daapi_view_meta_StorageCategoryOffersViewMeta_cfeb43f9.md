# gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:10Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseCategoryView", 
    "StorageCategoryOffersViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BaseCategoryView__playSound", 
    "_createDataProvider", 
    "_dispose", 
    "_formatCountString", 
    "_formatTotalCountString", 
    "_goodiesCache", 
    "_itemsCache", 
    "_makeFilterWarningVO", 
    "_makeFilterWarningVOWithIcon", 
    "_populate", 
    "_update", 
    "playInfoSound", 
    "scrolledToBottom", 
    "setActiveState"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseStorageCategoryViewMeta.BaseStorageCategoryViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._BaseCategoryView__playSound

- Kind: method
- Signature: (self, soundName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._createDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._formatCountString

- Kind: method
- Signature: (self, currentItemsCount, totalItemsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentItemsCount", 
      "totalItemsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._formatTotalCountString

- Kind: method
- Signature: (self, totalItemsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalItemsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._makeFilterWarningVO

- Kind: method
- Signature: (self, label, btnLabel, btnTooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "label", 
      "btnLabel", 
      "btnTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._makeFilterWarningVOWithIcon

- Kind: method
- Signature: (self, label, iconSource, btnLabel, btnTooltip, smallIcon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "label", 
      "iconSource", 
      "btnLabel", 
      "btnTooltip", 
      "smallIcon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._update

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView.playInfoSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView.scrolledToBottom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView.setActiveState

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.StorageCategoryOffersViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "navigateToStore", 
    "openOfferWindow"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
  ]
}

### gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.StorageCategoryOffersViewMeta.navigateToStore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.StorageCategoryOffersViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StorageCategoryOffersViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.StorageCategoryOffersViewMeta.openOfferWindow

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.StorageCategoryOffersViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StorageCategoryOffersViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._BaseCategoryView__playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._createDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._formatCountString (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._formatTotalCountString (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._makeFilterWarningVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._makeFilterWarningVOWithIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView.playInfoSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView.scrolledToBottom (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.BaseCategoryView — INHERITS → gui.Scaleform.daapi.view.meta.BaseStorageCategoryViewMeta.BaseStorageCategoryViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.StorageCategoryOffersViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.StorageCategoryOffersViewMeta.navigateToStore (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.StorageCategoryOffersViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.StorageCategoryOffersViewMeta.openOfferWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.StorageCategoryOffersViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:10Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 16 relationships.
