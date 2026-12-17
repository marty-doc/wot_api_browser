# gui.impl.lobby.hangar.base.vehicle_playlists_helper runtime API

- Module: gui.impl.lobby.hangar.base.vehicle_playlists_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:03Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.base.vehicle_playlists_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DefaultVehiclePlaylistsGuiHelper", 
    "EmptyVehiclePlaylistsGuiHelper", 
    "IVehiclePlaylistsGuiHelper", 
    "RandomVehiclePlaylistsGuiHelper", 
    "absolute_import", 
    "typing"
  ]
}

### gui.impl.lobby.hangar.base.vehicle_playlists_helper.DefaultVehiclePlaylistsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isPlaylistsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper"
  ]
}

### gui.impl.lobby.hangar.base.vehicle_playlists_helper.DefaultVehiclePlaylistsGuiHelper.isPlaylistsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.vehicle_playlists_helper.DefaultVehiclePlaylistsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicle_playlists_helper.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.vehicle_playlists_helper.EmptyVehiclePlaylistsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isPlaylistsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper"
  ]
}

### gui.impl.lobby.hangar.base.vehicle_playlists_helper.EmptyVehiclePlaylistsGuiHelper.isPlaylistsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.vehicle_playlists_helper.EmptyVehiclePlaylistsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicle_playlists_helper.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isPlaylistsSupported"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper.isPlaylistsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicle_playlists_helper.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.vehicle_playlists_helper.RandomVehiclePlaylistsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isPlaylistsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper"
  ]
}

### gui.impl.lobby.hangar.base.vehicle_playlists_helper.RandomVehiclePlaylistsGuiHelper.isPlaylistsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.vehicle_playlists_helper.RandomVehiclePlaylistsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicle_playlists_helper.py", 
    "first_line": 32, 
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

- gui.impl.lobby.hangar.base.vehicle_playlists_helper.DefaultVehiclePlaylistsGuiHelper — DECLARES_METHOD → gui.impl.lobby.hangar.base.vehicle_playlists_helper.DefaultVehiclePlaylistsGuiHelper.isPlaylistsSupported (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicle_playlists_helper.DefaultVehiclePlaylistsGuiHelper — INHERITS → gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicle_playlists_helper.EmptyVehiclePlaylistsGuiHelper — DECLARES_METHOD → gui.impl.lobby.hangar.base.vehicle_playlists_helper.EmptyVehiclePlaylistsGuiHelper.isPlaylistsSupported (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicle_playlists_helper.EmptyVehiclePlaylistsGuiHelper — INHERITS → gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper — DECLARES_METHOD → gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper.isPlaylistsSupported (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicle_playlists_helper.RandomVehiclePlaylistsGuiHelper — DECLARES_METHOD → gui.impl.lobby.hangar.base.vehicle_playlists_helper.RandomVehiclePlaylistsGuiHelper.isPlaylistsSupported (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicle_playlists_helper.RandomVehiclePlaylistsGuiHelper — INHERITS → gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicle_playlists_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:03Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 9 relationships.
