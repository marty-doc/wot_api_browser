# BWReplay runtime API

- Module: BWReplay
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:07Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### BWReplay

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "getCurrentTick", 
    "getNumLoadedTicks", 
    "getReplayHandler", 
    "getSpeedScale", 
    "getTotalTicks", 
    "getUpdateHz", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isLoaded", 
    "isPlaying", 
    "isSeekingToTick", 
    "numTicksLoaded", 
    "pausePlayback", 
    "resumePlayback", 
    "setCurrentTick", 
    "setSpeedScale", 
    "spaceID", 
    "startPlayback", 
    "stopPlayback", 
    "wg_injectNonVolatileUpdate", 
    "wg_withholdEntity"
  ]
}

### BWReplay.getCurrentTick

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getCurrentTick() -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getCurrentTick() -> int\n", 
    "kind": "native_callable"
  }
}

### BWReplay.getNumLoadedTicks

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getNumLoadedTicks() -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getNumLoadedTicks() -> int\n", 
    "kind": "native_callable"
  }
}

### BWReplay.getReplayHandler

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getReplayHandler() -> BW::ScriptObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getReplayHandler() -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### BWReplay.getSpeedScale

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getSpeedScale() -> float


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getSpeedScale() -> float\n", 
    "kind": "native_callable"
  }
}

### BWReplay.getTotalTicks

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getTotalTicks() -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getTotalTicks() -> int\n", 
    "kind": "native_callable"
  }
}

### BWReplay.getUpdateHz

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getUpdateHz() -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getUpdateHz() -> int\n", 
    "kind": "native_callable"
  }
}

### BWReplay.handleKeyEvent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

handleKeyEvent(arg0: BW::KeyEvent) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "handleKeyEvent(arg0: BW::KeyEvent) -> bool\n", 
    "kind": "native_callable"
  }
}

### BWReplay.handleMouseEvent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

handleMouseEvent(arg0: BW::MouseEvent) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "handleMouseEvent(arg0: BW::MouseEvent) -> bool\n", 
    "kind": "native_callable"
  }
}

### BWReplay.isLoaded

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isLoaded() -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isLoaded() -> bool\n", 
    "kind": "native_callable"
  }
}

### BWReplay.isPlaying

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isPlaying() -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isPlaying() -> bool\n", 
    "kind": "native_callable"
  }
}

### BWReplay.isSeekingToTick

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isSeekingToTick() -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isSeekingToTick() -> bool\n", 
    "kind": "native_callable"
  }
}

### BWReplay.numTicksLoaded

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

numTicksLoaded() -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "numTicksLoaded() -> int\n", 
    "kind": "native_callable"
  }
}

### BWReplay.pausePlayback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

pausePlayback() -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "pausePlayback() -> None\n", 
    "kind": "native_callable"
  }
}

### BWReplay.resumePlayback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

resumePlayback() -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "resumePlayback() -> None\n", 
    "kind": "native_callable"
  }
}

### BWReplay.setCurrentTick

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setCurrentTick(arg0: int) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setCurrentTick(arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### BWReplay.setSpeedScale

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setSpeedScale(arg0: float) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setSpeedScale(arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### BWReplay.spaceID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

spaceID() -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "spaceID() -> int\n", 
    "kind": "native_callable"
  }
}

### BWReplay.startPlayback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

startPlayback(url: unicode, publicKey: unicode, handler: BW::ScriptObject = None, localFilename: unicode = u'', volatileInjectionPeriod: int = -1) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "startPlayback(url: unicode, publicKey: unicode, handler: BW::ScriptObject = None, localFilename: unicode = u'', volatileInjectionPeriod: int = -1) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### BWReplay.stopPlayback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

stopPlayback() -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "stopPlayback() -> None\n", 
    "kind": "native_callable"
  }
}

### BWReplay.wg_injectNonVolatileUpdate

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

wg_injectNonVolatileUpdate(arg0: int, arg1: int, arg2: Vector3, arg3: Vector3) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "wg_injectNonVolatileUpdate(arg0: int, arg1: int, arg2: Vector3, arg3: Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### BWReplay.wg_withholdEntity

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

wg_withholdEntity(arg0: int, arg1: bool) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "wg_withholdEntity(arg0: int, arg1: bool) -> None\n", 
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

- 2026-12-17T11:51:07Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 0 relationships.
