# gui.impl.lobby.offers runtime API

- Module: gui.impl.lobby.offers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:24Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.impl.lobby.offers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "GF_RES_PROTOCOL", 
    "getAbsoluteUrl", 
    "getGfImagePath", 
    "offer_banner_window", 
    "offer_gift_dialog", 
    "offer_gifts_window", 
    "typing"
  ]
}

### gui.impl.lobby.offers.GF_RES_PROTOCOL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CACHED_IMG", 
    "CAMO", 
    "IMG", 
    "PNUM", 
    "SWF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.offers.getAbsoluteUrl

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.getGfImagePath

- Kind: function
- Signature: (imgPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "imgPath"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/__init__.py", 
    "first_line": 7, 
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

- gui.impl.lobby.offers.GF_RES_PROTOCOL — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers — IMPORTS → gui.impl.lobby.offers.offer_banner_window (Runtime module namespace reference)
- gui.impl.lobby.offers — IMPORTS → gui.impl.lobby.offers.offer_gift_dialog (Runtime module namespace reference)
- gui.impl.lobby.offers — IMPORTS → gui.impl.lobby.offers.offer_gifts_window (Runtime module namespace reference)
- gui.impl.lobby.offers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:24Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 5 relationships.
