# _WWISE runtime API

- Module: _WWISE
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:58Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### _WWISE

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "PySound", 
    "RTPCValue", 
    "SoundObject", 
    "WG_isMSR", 
    "WG_lightSoundRemove", 
    "WG_loadLogin", 
    "WW_addMarkerListener", 
    "WW_eventGlobal", 
    "WW_eventGlobalPos", 
    "WW_eventGlobalSync", 
    "WW_getCameraOriented", 
    "WW_getRTPCValue", 
    "WW_getSound", 
    "WW_getSoundCallback", 
    "WW_getSoundObject", 
    "WW_getSoundPos", 
    "WW_getSystemSpeakersConfig", 
    "WW_getUserSpeakersConfig", 
    "WW_isInitialised", 
    "WW_onMemoryCritical", 
    "WW_playCameraOriented", 
    "WW_prepareMP3", 
    "WW_removeMarkerListener", 
    "WW_setLowQuality", 
    "WW_setMasterVolume", 
    "WW_setRTCPGlobal", 
    "WW_setRTPCBus", 
    "WW_setRealm", 
    "WW_setSoundSystem", 
    "WW_setSpeakersConfig", 
    "WW_setState", 
    "WW_setSwitch", 
    "WW_setUserSpeakersConfig", 
    "WW_soundSystemInfo", 
    "WW_startProfilerCapture", 
    "WW_stopProfilerCapture", 
    "WW_switchDebugMessagesType", 
    "WWsetCameraShift", 
    "activateRemapping", 
    "createPlaybackPool", 
    "deactivateRemapping", 
    "playSound", 
    "setLanguage"
  ]
}

### _WWISE.PySound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "isPlaying", 
    "matrixProvider", 
    "name", 
    "play", 
    "releaseMatrix", 
    "restart", 
    "setCallback", 
    "setDirection", 
    "setPosition", 
    "setRTPC", 
    "setSwitch", 
    "stop", 
    "unlink", 
    "volume"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### _WWISE.PySound.isPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_WWISE.PySound"
}

### _WWISE.PySound.matrixProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_WWISE.PySound"
}

### _WWISE.PySound.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_WWISE.PySound"
}

### _WWISE.PySound.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

play(self: _WWISE.PySound) -> bool


Attributes JSON:
{
  "owner_class": "_WWISE.PySound", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "play(self: _WWISE.PySound) -> bool\n", 
    "kind": "native_callable"
  }
}

### _WWISE.PySound.releaseMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

releaseMatrix(self: _WWISE.PySound) -> None


Attributes JSON:
{
  "owner_class": "_WWISE.PySound", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "releaseMatrix(self: _WWISE.PySound) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.PySound.restart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

restart(self: _WWISE.PySound) -> None


Attributes JSON:
{
  "owner_class": "_WWISE.PySound", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "restart(self: _WWISE.PySound) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.PySound.setCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setCallback(self: _WWISE.PySound, arg0: function) -> None


Attributes JSON:
{
  "owner_class": "_WWISE.PySound", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setCallback(self: _WWISE.PySound, arg0: function) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.PySound.setDirection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setDirection(self: _WWISE.PySound, arg0: Vector3) -> None


Attributes JSON:
{
  "owner_class": "_WWISE.PySound", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setDirection(self: _WWISE.PySound, arg0: Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.PySound.setPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPosition(self: _WWISE.PySound, arg0: Matrix) -> None


Attributes JSON:
{
  "owner_class": "_WWISE.PySound", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPosition(self: _WWISE.PySound, arg0: Matrix) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.PySound.setRTPC

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRTPC(self: _WWISE.PySound, arg0: unicode, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "_WWISE.PySound", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRTPC(self: _WWISE.PySound, arg0: unicode, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.PySound.setSwitch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setSwitch(self: _WWISE.PySound, arg0: unicode, arg1: unicode) -> None


Attributes JSON:
{
  "owner_class": "_WWISE.PySound", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setSwitch(self: _WWISE.PySound, arg0: unicode, arg1: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.PySound.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: _WWISE.PySound, fadeOut: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "_WWISE.PySound", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: _WWISE.PySound, fadeOut: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.PySound.unlink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

unlink(self: _WWISE.PySound) -> None


Attributes JSON:
{
  "owner_class": "_WWISE.PySound", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "unlink(self: _WWISE.PySound) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.PySound.volume

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_WWISE.PySound"
}

### _WWISE.RTPCValue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "set"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### _WWISE.RTPCValue.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: _WWISE.RTPCValue, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "_WWISE.RTPCValue", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: _WWISE.RTPCValue, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.SoundObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "isPlaying", 
    "matrixProvider", 
    "name", 
    "play", 
    "setDopplerEffect", 
    "setRTPC", 
    "setSwitch", 
    "stop", 
    "stopAll", 
    "stopDopplerEffect", 
    "volume"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### _WWISE.SoundObject.isPlaying

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isPlaying(self: _WWISE.SoundObject, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_WWISE.SoundObject", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isPlaying(self: _WWISE.SoundObject, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _WWISE.SoundObject.matrixProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_WWISE.SoundObject"
}

### _WWISE.SoundObject.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_WWISE.SoundObject"
}

### _WWISE.SoundObject.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

play(self: _WWISE.SoundObject, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_WWISE.SoundObject", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "play(self: _WWISE.SoundObject, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _WWISE.SoundObject.setDopplerEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setDopplerEffect(self: _WWISE.SoundObject, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "_WWISE.SoundObject", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setDopplerEffect(self: _WWISE.SoundObject, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.SoundObject.setRTPC

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRTPC(self: _WWISE.SoundObject, arg0: unicode, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "_WWISE.SoundObject", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRTPC(self: _WWISE.SoundObject, arg0: unicode, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.SoundObject.setSwitch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setSwitch(self: _WWISE.SoundObject, arg0: unicode, arg1: unicode) -> None


Attributes JSON:
{
  "owner_class": "_WWISE.SoundObject", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setSwitch(self: _WWISE.SoundObject, arg0: unicode, arg1: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.SoundObject.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: _WWISE.SoundObject, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "_WWISE.SoundObject", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: _WWISE.SoundObject, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.SoundObject.stopAll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stopAll(self: _WWISE.SoundObject) -> None


Attributes JSON:
{
  "owner_class": "_WWISE.SoundObject", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stopAll(self: _WWISE.SoundObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.SoundObject.stopDopplerEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stopDopplerEffect(self: _WWISE.SoundObject) -> None


Attributes JSON:
{
  "owner_class": "_WWISE.SoundObject", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stopDopplerEffect(self: _WWISE.SoundObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.SoundObject.volume

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_WWISE.SoundObject"
}

### _WWISE.WG_isMSR

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WG_isMSR() -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WG_isMSR() -> bool\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WG_lightSoundRemove

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WG_lightSoundRemove(arg0: int, arg1: int, arg2: int) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WG_lightSoundRemove(arg0: int, arg1: int, arg2: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WG_loadLogin

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WG_loadLogin() -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WG_loadLogin() -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_addMarkerListener

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_addMarkerListener(arg0: object) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_addMarkerListener(arg0: object) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_eventGlobal

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_eventGlobal(eventId: unicode, checkSoundBankName: unicode = u'') -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_eventGlobal(eventId: unicode, checkSoundBankName: unicode = u'') -> bool\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_eventGlobalPos

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_eventGlobalPos(arg0: unicode, arg1: Vector3) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_eventGlobalPos(arg0: unicode, arg1: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_eventGlobalSync

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_eventGlobalSync(arg0: unicode) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_eventGlobalSync(arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_getCameraOriented

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_getCameraOriented(arg0: Optional[unicode], arg1: Vector3) -> object


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_getCameraOriented(arg0: Optional[unicode], arg1: Vector3) -> object\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_getRTPCValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_getRTPCValue(paramName: unicode, PySoundPtr: BW::PySound = None) -> _WWISE.RTPCValue


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_getRTPCValue(paramName: unicode, PySoundPtr: BW::PySound = None) -> _WWISE.RTPCValue\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_getSound

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_getSound(eventId: Optional[unicode] = None, objectId: Optional[unicode] = None, matrixPtr: Math.MatrixProvider, localPos: Vector3) -> object


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_getSound(eventId: Optional[unicode] = None, objectId: Optional[unicode] = None, matrixPtr: Math.MatrixProvider, localPos: Vector3) -> object\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_getSoundCallback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_getSoundCallback(arg0: Optional[unicode], arg1: Optional[unicode], arg2: Math.MatrixProvider, arg3: function) -> object


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_getSoundCallback(arg0: Optional[unicode], arg1: Optional[unicode], arg2: Math.MatrixProvider, arg3: function) -> object\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_getSoundObject

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_getSoundObject(arg0: Optional[unicode], arg1: Math.MatrixProvider, arg2: Vector3, arg3: bool) -> object


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_getSoundObject(arg0: Optional[unicode], arg1: Math.MatrixProvider, arg2: Vector3, arg3: bool) -> object\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_getSoundPos

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_getSoundPos(arg0: Optional[unicode], arg1: Optional[unicode], arg2: Vector3) -> object


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_getSoundPos(arg0: Optional[unicode], arg1: Optional[unicode], arg2: Vector3) -> object\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_getSystemSpeakersConfig

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_getSystemSpeakersConfig() -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_getSystemSpeakersConfig() -> int\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_getUserSpeakersConfig

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_getUserSpeakersConfig() -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_getUserSpeakersConfig() -> int\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_isInitialised

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_isInitialised() -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_isInitialised() -> bool\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_onMemoryCritical

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_onMemoryCritical() -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_onMemoryCritical() -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_playCameraOriented

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_playCameraOriented(arg0: unicode, arg1: Vector3) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_playCameraOriented(arg0: unicode, arg1: Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_prepareMP3

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_prepareMP3(arg0: unicode) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_prepareMP3(arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_removeMarkerListener

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_removeMarkerListener(arg0: object) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_removeMarkerListener(arg0: object) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_setLowQuality

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_setLowQuality(arg0: bool) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_setLowQuality(arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_setMasterVolume

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_setMasterVolume(arg0: float) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_setMasterVolume(arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_setRTCPGlobal

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_setRTCPGlobal(arg0: unicode, arg1: object) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_setRTCPGlobal(arg0: unicode, arg1: object) -> bool\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_setRTPCBus

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_setRTPCBus(arg0: unicode, arg1: object) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_setRTPCBus(arg0: unicode, arg1: object) -> bool\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_setRealm

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_setRealm(arg0: unicode) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_setRealm(arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_setSoundSystem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_setSoundSystem(arg0: int) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_setSoundSystem(arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_setSpeakersConfig

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_setSpeakersConfig(arg0: int) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_setSpeakersConfig(arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_setState

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_setState(arg0: unicode, arg1: unicode) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_setState(arg0: unicode, arg1: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_setSwitch

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_setSwitch(arg0: unicode, arg1: unicode) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_setSwitch(arg0: unicode, arg1: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_setUserSpeakersConfig

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_setUserSpeakersConfig(arg0: int) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_setUserSpeakersConfig(arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_soundSystemInfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_soundSystemInfo() -> unicode


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_soundSystemInfo() -> unicode\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_startProfilerCapture

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_startProfilerCapture() -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_startProfilerCapture() -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_stopProfilerCapture

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_stopProfilerCapture() -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_stopProfilerCapture() -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WW_switchDebugMessagesType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WW_switchDebugMessagesType(arg0: int) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WW_switchDebugMessagesType(arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.WWsetCameraShift

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WWsetCameraShift(arg0: Math.MatrixProvider) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WWsetCameraShift(arg0: Math.MatrixProvider) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.activateRemapping

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

activateRemapping(arg0: unicode) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "activateRemapping(arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.createPlaybackPool

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createPlaybackPool(arg0: unicode, arg1: int, arg2: float) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "createPlaybackPool(arg0: unicode, arg1: int, arg2: float) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.deactivateRemapping

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

deactivateRemapping(arg0: unicode) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "deactivateRemapping(arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.playSound

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

playSound(eventName: unicode, position: Matrix, params: sequence, scriptSwitches: object = None) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "playSound(eventName: unicode, position: Matrix, params: sequence, scriptSwitches: object = None) -> None\n", 
    "kind": "native_callable"
  }
}

### _WWISE.setLanguage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setLanguage(arg0: unicode) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setLanguage(arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- _WWISE.PySound — DECLARES_METHOD → _WWISE.PySound.play (Runtime class dictionary)
- _WWISE.PySound — DECLARES_METHOD → _WWISE.PySound.releaseMatrix (Runtime class dictionary)
- _WWISE.PySound — DECLARES_METHOD → _WWISE.PySound.restart (Runtime class dictionary)
- _WWISE.PySound — DECLARES_METHOD → _WWISE.PySound.setCallback (Runtime class dictionary)
- _WWISE.PySound — DECLARES_METHOD → _WWISE.PySound.setDirection (Runtime class dictionary)
- _WWISE.PySound — DECLARES_METHOD → _WWISE.PySound.setPosition (Runtime class dictionary)
- _WWISE.PySound — DECLARES_METHOD → _WWISE.PySound.setRTPC (Runtime class dictionary)
- _WWISE.PySound — DECLARES_METHOD → _WWISE.PySound.setSwitch (Runtime class dictionary)
- _WWISE.PySound — DECLARES_METHOD → _WWISE.PySound.stop (Runtime class dictionary)
- _WWISE.PySound — DECLARES_METHOD → _WWISE.PySound.unlink (Runtime class dictionary)
- _WWISE.PySound — DECLARES_PROPERTY → _WWISE.PySound.isPlaying (Runtime property descriptor)
- _WWISE.PySound — DECLARES_PROPERTY → _WWISE.PySound.matrixProvider (Runtime property descriptor)
- _WWISE.PySound — DECLARES_PROPERTY → _WWISE.PySound.name (Runtime property descriptor)
- _WWISE.PySound — DECLARES_PROPERTY → _WWISE.PySound.volume (Runtime property descriptor)
- _WWISE.PySound — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- _WWISE.RTPCValue — DECLARES_METHOD → _WWISE.RTPCValue.set (Runtime class dictionary)
- _WWISE.RTPCValue — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- _WWISE.SoundObject — DECLARES_METHOD → _WWISE.SoundObject.isPlaying (Runtime class dictionary)
- _WWISE.SoundObject — DECLARES_METHOD → _WWISE.SoundObject.play (Runtime class dictionary)
- _WWISE.SoundObject — DECLARES_METHOD → _WWISE.SoundObject.setDopplerEffect (Runtime class dictionary)
- _WWISE.SoundObject — DECLARES_METHOD → _WWISE.SoundObject.setRTPC (Runtime class dictionary)
- _WWISE.SoundObject — DECLARES_METHOD → _WWISE.SoundObject.setSwitch (Runtime class dictionary)
- _WWISE.SoundObject — DECLARES_METHOD → _WWISE.SoundObject.stop (Runtime class dictionary)
- _WWISE.SoundObject — DECLARES_METHOD → _WWISE.SoundObject.stopAll (Runtime class dictionary)
- _WWISE.SoundObject — DECLARES_METHOD → _WWISE.SoundObject.stopDopplerEffect (Runtime class dictionary)
- _WWISE.SoundObject — DECLARES_PROPERTY → _WWISE.SoundObject.matrixProvider (Runtime property descriptor)
- _WWISE.SoundObject — DECLARES_PROPERTY → _WWISE.SoundObject.name (Runtime property descriptor)
- _WWISE.SoundObject — DECLARES_PROPERTY → _WWISE.SoundObject.volume (Runtime property descriptor)
- _WWISE.SoundObject — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:58Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 29 relationships.
