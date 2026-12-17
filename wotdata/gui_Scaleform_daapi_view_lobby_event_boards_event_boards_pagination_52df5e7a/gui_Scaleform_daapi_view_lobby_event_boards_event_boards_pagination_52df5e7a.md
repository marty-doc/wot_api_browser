# gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination runtime API

- Module: gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:10Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "Event", 
    "EventBoardsPagination", 
    "PaginationMeta", 
    "absolute_import", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "showPage", 
    "updatePage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.PaginationMeta.PaginationMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination.showPage

- Kind: method
- Signature: (self, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "direction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_pagination.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination.updatePage

- Kind: method
- Signature: (self, page, pagesAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "page", 
      "pagesAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_pagination.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setEnabledS", 
    "as_setPageS", 
    "showPage"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta.as_setEnabledS

- Kind: method
- Signature: (self, leftEnabled, rightEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftEnabled", 
      "rightEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PaginationMeta.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta.as_setPageS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PaginationMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta.showPage

- Kind: method
- Signature: (self, dir)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dir"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PaginationMeta.py", 
    "first_line": 11, 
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

- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination.showPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination.updatePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination — INHERITS → gui.Scaleform.daapi.view.meta.PaginationMeta.PaginationMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta.as_setEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta.as_setPageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta.showPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination — IMPORTS → Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:10Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 9 relationships.
