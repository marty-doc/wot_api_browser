# Steam runtime API

- Module: Steam
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:53Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### Steam

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "activateGameOverlayToWebPage(arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### Steam.gameOverlayActivated

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

gameOverlayActivated(arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "gameOverlayActivated(arg0: BW::ScriptObject) -> bool\n", 
    "kind": "native_callable"
  }
}

### Steam.getPersonaName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getPersonaName() -> unicode


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getPersonaName() -> unicode\n", 
    "kind": "native_callable"
  }
}

### Steam.getSteamID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getSteamID() -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getSteamID() -> int\n", 
    "kind": "native_callable"
  }
}

### Steam.init

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

init() -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "init() -> bool\n", 
    "kind": "native_callable"
  }
}

### Steam.isInited

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isInited() -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isInited() -> bool\n", 
    "kind": "native_callable"
  }
}

### Steam.isOverlayEnabled

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isOverlayEnabled() -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isOverlayEnabled() -> bool\n", 
    "kind": "native_callable"
  }
}

### Steam.microTxnAuthorizationResponse

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

microTxnAuthorizationResponse(arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "microTxnAuthorizationResponse(arg0: BW::ScriptObject) -> bool\n", 
    "kind": "native_callable"
  }
}

### Steam.steamIPCFailure

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

steamIPCFailure(arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "steamIPCFailure(arg0: BW::ScriptObject) -> bool\n", 
    "kind": "native_callable"
  }
}

### Steam.steamServersConnected

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

steamServersConnected(arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "steamServersConnected(arg0: BW::ScriptObject) -> bool\n", 
    "kind": "native_callable"
  }
}

### Steam.steamServersConnectedFailure

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

steamServersConnectedFailure(arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "steamServersConnectedFailure(arg0: BW::ScriptObject) -> bool\n", 
    "kind": "native_callable"
  }
}

### Steam.steamServersDisconnected

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

steamServersDisconnected(arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "steamServersDisconnected(arg0: BW::ScriptObject) -> bool\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:53Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 0 relationships.
