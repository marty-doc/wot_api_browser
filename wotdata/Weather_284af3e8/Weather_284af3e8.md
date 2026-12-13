# Weather runtime API

- Module: Weather
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:08Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### Weather

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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
  "attribute_count": 5, 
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
  "owner_class": "Weather.Listenable"
}

### Weather.Listenable.removeListener

- Kind: method
- Signature: (self, eventName, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Listenable"
}

### Weather.Weather

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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
  "owner_class": "Weather.Weather"
}

### Weather.Weather._animateVector4

- Kind: method
- Signature: (self, v4a, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather._onSystemSummoned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather._randomWeather

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather._setFadeSpeed

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather._systemReadySummon

- Kind: method
- Signature: (self, system, immediate, resummon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather._weatherSystemsForCurrentSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.ambient

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.fog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.isWeatherRandom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.newSystemByName

- Kind: method
- Signature: (self, systemName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.nextWeatherSystem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.onChangeSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.override

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.rain

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.summon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.sun

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.toggleRandomWeather

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.windGustiness

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.Weather.windSpeed

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.Weather"
}

### Weather.WeatherSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "owner_class": "Weather.WeatherSystem"
}

### Weather.WeatherSystem._loadSkyBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.WeatherSystem"
}

### Weather.WeatherSystem._onLoadSkyBoxes

- Kind: method
- Signature: (self, callback, resourceRef)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.WeatherSystem"
}

### Weather.WeatherSystem._unload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.WeatherSystem"
}

### Weather.WeatherSystem.edReloadSkyBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.WeatherSystem"
}

### Weather.WeatherSystem.edUnloadSkyBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.WeatherSystem"
}

### Weather.WeatherSystem.fadeIn

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.WeatherSystem"
}

### Weather.WeatherSystem.prepareResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.WeatherSystem"
}

### Weather.WeatherSystem.setFadeSpeed

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Weather.WeatherSystem"
}

### Weather.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Weather.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "callable": true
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

- 2026-12-13T12:38:08Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 39 relationships.
