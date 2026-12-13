# Steam runtime API

- Module: Steam
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:21Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### Steam

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "activateGameOverlayToWebPage", 
    "gameOverlayActivated", 
    "getPersonaName", 
    "getSteamID", 
    "init", 
    "isInited", 
    "isOverlayEnabled", 
    "microTxnAuthorizationResponse", 
    "steamIPCFailure", 
    "steamServersConnected", 
    "steamServersConnectedFailure", 
    "steamServersDisconnected"
  ]
}

### Steam.activateGameOverlayToWebPage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

activateGameOverlayToWebPage(arg0: unicode) -> None


Attributes JSON:
{
  "callable": true
}

### Steam.gameOverlayActivated

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

gameOverlayActivated(arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "callable": true
}

### Steam.getPersonaName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getPersonaName() -> unicode


Attributes JSON:
{
  "callable": true
}

### Steam.getSteamID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getSteamID() -> int


Attributes JSON:
{
  "callable": true
}

### Steam.init

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

init() -> bool


Attributes JSON:
{
  "callable": true
}

### Steam.isInited

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isInited() -> bool


Attributes JSON:
{
  "callable": true
}

### Steam.isOverlayEnabled

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isOverlayEnabled() -> bool


Attributes JSON:
{
  "callable": true
}

### Steam.microTxnAuthorizationResponse

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

microTxnAuthorizationResponse(arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "callable": true
}

### Steam.steamIPCFailure

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

steamIPCFailure(arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "callable": true
}

### Steam.steamServersConnected

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

steamServersConnected(arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "callable": true
}

### Steam.steamServersConnectedFailure

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

steamServersConnectedFailure(arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "callable": true
}

### Steam.steamServersDisconnected

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

steamServersDisconnected(arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:21Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 0 relationships.
