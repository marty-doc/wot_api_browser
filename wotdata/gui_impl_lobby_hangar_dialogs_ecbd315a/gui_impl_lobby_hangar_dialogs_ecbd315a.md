# gui.impl.lobby.hangar.dialogs runtime API

- Module: gui.impl.lobby.hangar.dialogs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:03Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.dialogs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AsyncReturn", 
    "FullScreenParamDialogView", 
    "absolute_import", 
    "dialogs", 
    "showTypeParamConfirmDialog", 
    "vehicle_playlists", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.hangar.dialogs.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "VIEW_MODEL", 
    "_FullScreenParamDialogView__additionalData", 
    "_FullScreenParamDialogView__params", 
    "_FullScreenParamDialogView__type", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_actionHandler", 
    "_closeHandler", 
    "_finalize", 
    "_getAdditionalData", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._actionHandler

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView"
}

### gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._closeHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView"
}

### gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView"
}

### gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView"
}

### gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView"
}

### gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView"
}

### gui.impl.lobby.hangar.dialogs.showTypeParamConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.dialogs.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.dialogs.wg_await

- Kind: function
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

- gui.impl.lobby.hangar.dialogs.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView — DECLARES_METHOD → gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._actionHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView — DECLARES_METHOD → gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._closeHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView — DECLARES_METHOD → gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView — DECLARES_METHOD → gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView — DECLARES_METHOD → gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView — DECLARES_PROPERTY → gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.hangar.dialogs — IMPORTS → gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.impl.lobby.hangar.dialogs — IMPORTS → gui.impl.lobby.hangar.dialogs.vehicle_playlists (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:08Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 10 relationships.
