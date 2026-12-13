# gui.battle_control.requests runtime API

- Module: gui.battle_control.requests
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:28Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.battle_control.requests

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "attribute_count": 7, 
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
  "owner_class": "gui.battle_control.requests.AvatarRequestsController"
}

### gui.battle_control.requests.AvatarRequestsController._getRequestTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.AvatarRequestsController"
}

### gui.battle_control.requests.AvatarRequestsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.AvatarRequestsController"
}

### gui.battle_control.requests.AvatarRequestsController.sendInvites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.AvatarRequestsController"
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

- 2026-12-12T22:43:18Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 8 relationships.
