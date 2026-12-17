# Weather runtime API

- Module: Weather
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:21Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### Weather

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "Listenable", 
    "Math", 
    "Personality", 
    "ResMgr", 
    "Weather", 
    "WeatherSystem", 
    "absolute_import", 
    "fini", 
    "makeCallbackWeak", 
    "print_function", 
    "random", 
    "s_weather", 
    "traceback", 
    "weather", 
    "weatherXML"
  ]
}

### Weather.Listenable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "addListener", 
    "removeListener"
  ], 
  "bases": []
}

### Weather.Listenable.addListener

- Kind: method
- Signature: (self, eventName, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Listenable", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Listener.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Listenable.removeListener

- Kind: method
- Signature: (self, eventName, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Listenable", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Listener.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_animateValue", 
    "_animateVector4", 
    "_onSystemSummoned", 
    "_randomWeather", 
    "_setFadeSpeed", 
    "_systemReadySummon", 
    "_weatherSystemsForCurrentSpace", 
    "ambient", 
    "fog", 
    "isWeatherRandom", 
    "newSystemByName", 
    "nextWeatherSystem", 
    "onChangeSpace", 
    "override", 
    "rain", 
    "summon", 
    "sun", 
    "toggleRandomWeather", 
    "windGustiness", 
    "windSpeed"
  ], 
  "bases": [
    "Listener.Listenable"
  ]
}

### Weather.Weather._animateValue

- Kind: method
- Signature: (self, value, v4a, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "value", 
      "v4a", 
      "index"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather._animateVector4

- Kind: method
- Signature: (self, v4a, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "v4a", 
      "value"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather._onSystemSummoned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather._randomWeather

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initial"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather._setFadeSpeed

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "duration"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather._systemReadySummon

- Kind: method
- Signature: (self, system, immediate, resummon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "system", 
      "immediate", 
      "resummon"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather._weatherSystemsForCurrentSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather.ambient

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather.fog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "applyToSystem"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather.isWeatherRandom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather.newSystemByName

- Kind: method
- Signature: (self, systemName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "systemName"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather.nextWeatherSystem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "direction", 
      "immediate"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather.onChangeSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "spaceID", 
      "spaceSettings"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "-1", 
      ""
    ], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather.override

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "systemName", 
      "immediate"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather.rain

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather.summon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "systemName", 
      "immediate", 
      "serverSync", 
      "resummon"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather.sun

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather.toggleRandomWeather

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather.windGustiness

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.Weather.windSpeed

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speed"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.WeatherSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_fogAmount", 
    "_loadSkyBoxes", 
    "_onLoadSkyBoxes", 
    "_unload", 
    "edReloadSkyBoxes", 
    "edUnloadSkyBoxes", 
    "fadeIn", 
    "prepareResources", 
    "setFadeSpeed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Weather.WeatherSystem._fogAmount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.WeatherSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.WeatherSystem._loadSkyBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.WeatherSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "immediate"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.WeatherSystem._onLoadSkyBoxes

- Kind: method
- Signature: (self, callback, resourceRef)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.WeatherSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resourceRef"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.WeatherSystem._unload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.WeatherSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.WeatherSystem.edReloadSkyBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.WeatherSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.WeatherSystem.edUnloadSkyBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.WeatherSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.WeatherSystem.fadeIn

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.WeatherSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fadingIn", 
      "fadeSpeed", 
      "immediate"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.WeatherSystem.prepareResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.WeatherSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "immediate"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.WeatherSystem.setFadeSpeed

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.WeatherSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "duration"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Weather.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Weather.s_weather

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### Weather.weather

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/Weather.py", 
    "first_line": 495, 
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

- Weather.Listenable — DECLARES_METHOD → Weather.Listenable.addListener (Runtime class dictionary)
- Weather.Listenable — DECLARES_METHOD → Weather.Listenable.removeListener (Runtime class dictionary)
- Weather.WeatherSystem — DECLARES_METHOD → Weather.WeatherSystem._fogAmount (Runtime class dictionary)
- Weather.WeatherSystem — DECLARES_METHOD → Weather.WeatherSystem._loadSkyBoxes (Runtime class dictionary)
- Weather.WeatherSystem — DECLARES_METHOD → Weather.WeatherSystem._onLoadSkyBoxes (Runtime class dictionary)
- Weather.WeatherSystem — DECLARES_METHOD → Weather.WeatherSystem._unload (Runtime class dictionary)
- Weather.WeatherSystem — DECLARES_METHOD → Weather.WeatherSystem.edReloadSkyBoxes (Runtime class dictionary)
- Weather.WeatherSystem — DECLARES_METHOD → Weather.WeatherSystem.edUnloadSkyBoxes (Runtime class dictionary)
- Weather.WeatherSystem — DECLARES_METHOD → Weather.WeatherSystem.fadeIn (Runtime class dictionary)
- Weather.WeatherSystem — DECLARES_METHOD → Weather.WeatherSystem.prepareResources (Runtime class dictionary)
- Weather.WeatherSystem — DECLARES_METHOD → Weather.WeatherSystem.setFadeSpeed (Runtime class dictionary)
- Weather.WeatherSystem — INHERITS → __builtin__.object (Runtime class __bases__)
- Weather.Weather — DECLARES_METHOD → Weather.Weather._animateValue (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather._animateVector4 (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather._onSystemSummoned (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather._randomWeather (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather._setFadeSpeed (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather._systemReadySummon (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather._weatherSystemsForCurrentSpace (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather.ambient (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather.fog (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather.isWeatherRandom (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather.newSystemByName (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather.nextWeatherSystem (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather.onChangeSpace (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather.override (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather.rain (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather.summon (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather.sun (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather.toggleRandomWeather (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather.windGustiness (Runtime class dictionary)
- Weather.Weather — DECLARES_METHOD → Weather.Weather.windSpeed (Runtime class dictionary)
- Weather.Weather — INHERITS → Listener.Listenable (Runtime class __bases__)
- Weather — IMPORTS → BigWorld (Runtime module namespace reference)
- Weather — IMPORTS → Math (Runtime module namespace reference)
- Weather — IMPORTS → ResMgr (Runtime module namespace reference)
- Weather — IMPORTS → game (Runtime module namespace reference)
- Weather — IMPORTS → random (Runtime module namespace reference)
- Weather — IMPORTS → traceback (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:21Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 39 relationships.
