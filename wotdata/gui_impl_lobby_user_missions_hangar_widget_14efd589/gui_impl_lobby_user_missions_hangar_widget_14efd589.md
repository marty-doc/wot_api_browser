# gui.impl.lobby.user_missions.hangar_widget runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:02Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "absolute_import", 
    "event_banners", 
    "getUserMissionsConfig", 
    "overlap_ctrl", 
    "plugins", 
    "presenters", 
    "providers", 
    "services", 
    "tooltip_positioner", 
    "typing", 
    "user_misson_controller", 
    "utils"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.getUserMissionsConfig

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "manager"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/__init__.py", 
    "first_line": 13, 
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

- gui.impl.lobby.user_missions.hangar_widget — IMPORTS → gui.impl.lobby.user_missions.hangar_widget.event_banners (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget — IMPORTS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget — IMPORTS → gui.impl.lobby.user_missions.hangar_widget.plugins (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget — IMPORTS → gui.impl.lobby.user_missions.hangar_widget.presenters (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget — IMPORTS → gui.impl.lobby.user_missions.hangar_widget.providers (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget — IMPORTS → gui.impl.lobby.user_missions.hangar_widget.services (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget — IMPORTS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget — IMPORTS → gui.impl.lobby.user_missions.hangar_widget.user_misson_controller (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget — IMPORTS → gui.impl.lobby.user_missions.hangar_widget.utils (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:02Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 10 relationships.
