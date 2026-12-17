# grinch.gui.impl.lobby.page.lobby_header runtime API

- Module: grinch.gui.impl.lobby.page.lobby_header
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:28Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### grinch.gui.impl.lobby.page.lobby_header

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GrinchLobbyHeader", 
    "LobbyHeader", 
    "R", 
    "absolute_import"
  ]
}

### grinch.gui.impl.lobby.page.lobby_header.GrinchLobbyHeader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.page.lobby_header.LobbyHeader"
  ]
}

### grinch.gui.impl.lobby.page.lobby_header.GrinchLobbyHeader._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.page.lobby_header.GrinchLobbyHeader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/page/lobby_header.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.page.lobby_header.LobbyHeader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_getPopOverLayer", 
    "_onLoading", 
    "setOldStyleViewFlag", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### grinch.gui.impl.lobby.page.lobby_header.LobbyHeader._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.page.lobby_header.LobbyHeader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/lobby_header.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.page.lobby_header.LobbyHeader._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.page.lobby_header.LobbyHeader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/lobby_header.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.page.lobby_header.LobbyHeader._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.page.lobby_header.LobbyHeader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/lobby_header.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.page.lobby_header.LobbyHeader._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.page.lobby_header.LobbyHeader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/lobby_header.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.impl.lobby.page.lobby_header.LobbyHeader.setOldStyleViewFlag

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.page.lobby_header.LobbyHeader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/lobby_header.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.page.lobby_header.LobbyHeader.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.page.lobby_header.LobbyHeader"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.impl.lobby.page.lobby_header.GrinchLobbyHeader — DECLARES_METHOD → grinch.gui.impl.lobby.page.lobby_header.GrinchLobbyHeader._getChildComponents (Runtime class dictionary)
- grinch.gui.impl.lobby.page.lobby_header.GrinchLobbyHeader — INHERITS → gui.impl.lobby.page.lobby_header.LobbyHeader (Runtime class __bases__)
- grinch.gui.impl.lobby.page.lobby_header.LobbyHeader — DECLARES_METHOD → grinch.gui.impl.lobby.page.lobby_header.LobbyHeader._finalize (Runtime class dictionary)
- grinch.gui.impl.lobby.page.lobby_header.LobbyHeader — DECLARES_METHOD → grinch.gui.impl.lobby.page.lobby_header.LobbyHeader._getChildComponents (Runtime class dictionary)
- grinch.gui.impl.lobby.page.lobby_header.LobbyHeader — DECLARES_METHOD → grinch.gui.impl.lobby.page.lobby_header.LobbyHeader._getPopOverLayer (Runtime class dictionary)
- grinch.gui.impl.lobby.page.lobby_header.LobbyHeader — DECLARES_METHOD → grinch.gui.impl.lobby.page.lobby_header.LobbyHeader._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.page.lobby_header.LobbyHeader — DECLARES_METHOD → grinch.gui.impl.lobby.page.lobby_header.LobbyHeader.setOldStyleViewFlag (Runtime class dictionary)
- grinch.gui.impl.lobby.page.lobby_header.LobbyHeader — DECLARES_PROPERTY → grinch.gui.impl.lobby.page.lobby_header.LobbyHeader.viewModel (Runtime property descriptor)
- grinch.gui.impl.lobby.page.lobby_header.LobbyHeader — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:28Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
