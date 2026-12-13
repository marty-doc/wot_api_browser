# gui.impl.lobby.hangar.dialogs.vehicle_playlists runtime API

- Module: gui.impl.lobby.hangar.dialogs.vehicle_playlists
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:59:08Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.dialogs.vehicle_playlists

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AsyncReturn", 
    "EMPTY_DIALOG_PARAMS", 
    "R", 
    "VehPlaylistsDialogType", 
    "absolute_import", 
    "showSaveBeforeLeavePlaylistDialog", 
    "showTypeParamConfirmDialog", 
    "showTypeParamPlaylistDialog", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.hangar.dialogs.vehicle_playlists.AsyncReturn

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

### gui.impl.lobby.hangar.dialogs.vehicle_playlists.EMPTY_DIALOG_PARAMS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.hangar.dialogs.vehicle_playlists.VehPlaylistsDialogType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DELETE", 
    "IMPORT", 
    "SAVE_BEFORE_LEAVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.dialogs.vehicle_playlists.showSaveBeforeLeavePlaylistDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.dialogs.vehicle_playlists.showTypeParamConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.dialogs.vehicle_playlists.showTypeParamPlaylistDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.dialogs.vehicle_playlists.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.dialogs.vehicle_playlists.wg_await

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

- gui.impl.lobby.hangar.dialogs.vehicle_playlists.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.hangar.dialogs.vehicle_playlists.VehPlaylistsDialogType — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:08Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 2 relationships.
