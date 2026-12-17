# grinch.gui.impl.lobby runtime API

- Module: grinch.gui.impl.lobby
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:25Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### grinch.gui.impl.lobby

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "GRINCH_UNIT_RESTRICTION", 
    "R", 
    "_EXT_INVALID_UNIT_MESSAGE_GETTERS", 
    "_getGrinchRestrictions", 
    "absolute_import", 
    "backport", 
    "banner_entry_point", 
    "i18n", 
    "mode_selector", 
    "page", 
    "platoon", 
    "post_battle", 
    "registerGrinchUnitRestrictionMessages"
  ]
}

### grinch.gui.impl.lobby.GRINCH_UNIT_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ROLE_FULL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.UNIT_RESTRICTION", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.impl.lobby._getGrinchRestrictions

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/__init__.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.registerGrinchUnitRestrictionMessages

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/__init__.py", 
    "first_line": 19, 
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

- grinch.gui.impl.lobby.GRINCH_UNIT_RESTRICTION — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.impl.lobby.GRINCH_UNIT_RESTRICTION — INHERITS → gui.prb_control.settings.UNIT_RESTRICTION (Runtime class __bases__)
- grinch.gui.impl.lobby — IMPORTS → grinch.gui.impl.lobby.banner_entry_point (Runtime module namespace reference)
- grinch.gui.impl.lobby — IMPORTS → grinch.gui.impl.lobby.mode_selector (Runtime module namespace reference)
- grinch.gui.impl.lobby — IMPORTS → grinch.gui.impl.lobby.page (Runtime module namespace reference)
- grinch.gui.impl.lobby — IMPORTS → grinch.gui.impl.lobby.platoon (Runtime module namespace reference)
- grinch.gui.impl.lobby — IMPORTS → grinch.gui.impl.lobby.post_battle (Runtime module namespace reference)
- grinch.gui.impl.lobby — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- grinch.gui.impl.lobby — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:25Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 9 relationships.
