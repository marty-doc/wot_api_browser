# gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:38:20Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CyberSportMainWindowMeta", 
    "RallyMainWindowWithSearch"
  ]
}

### gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta.CyberSportMainWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "showHelp"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.RallyMainWindowWithSearch.RallyMainWindowWithSearch"
  ]
}

### gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta.CyberSportMainWindowMeta.showHelp

- Kind: method
- Signature: (self, helpId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta.CyberSportMainWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "helpId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CyberSportMainWindowMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta.RallyMainWindowWithSearch

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RallyMainWindowWithSearchMeta.RallyMainWindowWithSearchMeta"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta.CyberSportMainWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta.CyberSportMainWindowMeta.showHelp (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta.CyberSportMainWindowMeta — INHERITS → gui.Scaleform.daapi.view.lobby.rally.RallyMainWindowWithSearch.RallyMainWindowWithSearch (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta.RallyMainWindowWithSearch — INHERITS → gui.Scaleform.daapi.view.meta.RallyMainWindowWithSearchMeta.RallyMainWindowWithSearchMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:38:20Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
