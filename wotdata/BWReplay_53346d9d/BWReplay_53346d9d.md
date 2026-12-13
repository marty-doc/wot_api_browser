# BWReplay runtime API

- Module: BWReplay
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:08Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### BWReplay

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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
  "callable": true
}

### BWReplay.getNumLoadedTicks

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getNumLoadedTicks() -> int


Attributes JSON:
{
  "callable": true
}

### BWReplay.getReplayHandler

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getReplayHandler() -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### BWReplay.getSpeedScale

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getSpeedScale() -> float


Attributes JSON:
{
  "callable": true
}

### BWReplay.getTotalTicks

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getTotalTicks() -> int


Attributes JSON:
{
  "callable": true
}

### BWReplay.getUpdateHz

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getUpdateHz() -> int


Attributes JSON:
{
  "callable": true
}

### BWReplay.handleKeyEvent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

handleKeyEvent(arg0: BW::KeyEvent) -> bool


Attributes JSON:
{
  "callable": true
}

### BWReplay.handleMouseEvent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

handleMouseEvent(arg0: BW::MouseEvent) -> bool


Attributes JSON:
{
  "callable": true
}

### BWReplay.isLoaded

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isLoaded() -> bool


Attributes JSON:
{
  "callable": true
}

### BWReplay.isPlaying

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isPlaying() -> bool


Attributes JSON:
{
  "callable": true
}

### BWReplay.isSeekingToTick

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isSeekingToTick() -> bool


Attributes JSON:
{
  "callable": true
}

### BWReplay.numTicksLoaded

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

numTicksLoaded() -> int


Attributes JSON:
{
  "callable": true
}

### BWReplay.pausePlayback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

pausePlayback() -> None


Attributes JSON:
{
  "callable": true
}

### BWReplay.resumePlayback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

resumePlayback() -> None


Attributes JSON:
{
  "callable": true
}

### BWReplay.setCurrentTick

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setCurrentTick(arg0: int) -> bool


Attributes JSON:
{
  "callable": true
}

### BWReplay.setSpeedScale

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setSpeedScale(arg0: float) -> None


Attributes JSON:
{
  "callable": true
}

### BWReplay.spaceID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

spaceID() -> int


Attributes JSON:
{
  "callable": true
}

### BWReplay.startPlayback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

startPlayback(url: unicode, publicKey: unicode, handler: BW::ScriptObject = None, localFilename: unicode = u'', volatileInjectionPeriod: int = -1) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### BWReplay.stopPlayback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

stopPlayback() -> None


Attributes JSON:
{
  "callable": true
}

### BWReplay.wg_injectNonVolatileUpdate

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

wg_injectNonVolatileUpdate(arg0: int, arg1: int, arg2: Vector3, arg3: Vector3) -> None


Attributes JSON:
{
  "callable": true
}

### BWReplay.wg_withholdEntity

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

wg_withholdEntity(arg0: int, arg1: bool) -> None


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

- 2026-12-12T22:38:20Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 0 relationships.
