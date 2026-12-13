# gui.Scaleform.daapi.view.login.login_modes.steam_mode runtime API

- Module: gui.Scaleform.daapi.view.login.login_modes.steam_mode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:32Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.login.login_modes.steam_mode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseWgcMode", 
    "DialogsInterface", 
    "IGameplayLogic", 
    "SteamMode", 
    "WGC", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onWgcError", 
    "destroy", 
    "doLogin", 
    "login", 
    "onPopulate", 
    "showRememberServerWarning", 
    "skipRejectionError", 
    "updateForm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.login.login_modes.base_mode.BaseMode"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode._onWgcError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.doLogin

- Kind: method
- Signature: (self, userName, password, serverName, isSocialToken2Login)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.login

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.showRememberServerWarning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.skipRejectionError

- Kind: method
- Signature: (self, loginStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.updateForm

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SteamMode__checkWgcAvailable", 
    "_SteamMode__gameplay", 
    "_SteamMode__onDialogCallback", 
    "_onWgcError", 
    "onPopulate", 
    "updateForm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.login.login_modes.base_wgc_mode.BaseWgcMode"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode._SteamMode__checkWgcAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode._SteamMode__onDialogCallback

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode._onWgcError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode.onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode.updateForm

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode._onWgcError (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.doLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.skipRejectionError (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.updateForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.login (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.showRememberServerWarning (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode — INHERITS → gui.Scaleform.daapi.view.login.login_modes.base_mode.BaseMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode._SteamMode__checkWgcAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode._SteamMode__onDialogCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode._onWgcError (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode.onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode.updateForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode — INHERITS → gui.Scaleform.daapi.view.login.login_modes.base_wgc_mode.BaseWgcMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode — IMPORTS → WGC (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:32Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 34 relationships.
