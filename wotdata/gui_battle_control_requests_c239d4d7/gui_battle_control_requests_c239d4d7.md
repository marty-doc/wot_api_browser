# gui.battle_control.requests runtime API

- Module: gui.battle_control.requests
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:50Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.battle_control.requests

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AvatarRequestsController", 
    "absolute_import", 
    "context", 
    "controller", 
    "settings"
  ]
}

### gui.battle_control.requests.AvatarRequestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getHandlerByRequestType", 
    "_getRequestTimeOut", 
    "fini", 
    "sendInvites"
  ], 
  "bases": [
    "gui.shared.utils.requesters.RequestsController.RequestsController"
  ]
}

### gui.battle_control.requests.AvatarRequestsController._getHandlerByRequestType

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.AvatarRequestsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/requests/controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.requests.AvatarRequestsController._getRequestTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.AvatarRequestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/requests/controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.requests.AvatarRequestsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.AvatarRequestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/requests/controller.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.requests.AvatarRequestsController.sendInvites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.AvatarRequestsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/requests/controller.py", 
    "first_line": 87, 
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

- gui.battle_control.requests.AvatarRequestsController — DECLARES_METHOD → gui.battle_control.requests.AvatarRequestsController._getHandlerByRequestType (Runtime class dictionary)
- gui.battle_control.requests.AvatarRequestsController — DECLARES_METHOD → gui.battle_control.requests.AvatarRequestsController._getRequestTimeOut (Runtime class dictionary)
- gui.battle_control.requests.AvatarRequestsController — DECLARES_METHOD → gui.battle_control.requests.AvatarRequestsController.fini (Runtime class dictionary)
- gui.battle_control.requests.AvatarRequestsController — DECLARES_METHOD → gui.battle_control.requests.AvatarRequestsController.sendInvites (Runtime class dictionary)
- gui.battle_control.requests.AvatarRequestsController — INHERITS → gui.shared.utils.requesters.RequestsController.RequestsController (Runtime class __bases__)
- gui.battle_control.requests — IMPORTS → gui.battle_control.requests.context (Runtime module namespace reference)
- gui.battle_control.requests — IMPORTS → gui.battle_control.requests.controller (Runtime module namespace reference)
- gui.battle_control.requests — IMPORTS → gui.battle_control.requests.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:50Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 8 relationships.
