# wotdecorators runtime API

- Module: wotdecorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:30Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### wotdecorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "Any", 
    "CLASS", 
    "CRITICAL_ERROR", 
    "Callable", 
    "Generic", 
    "IS_BASEAPP", 
    "IS_CELLAPP", 
    "IS_DEVELOPMENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_TIME_WARNING", 
    "SERVER_TICK_LENGTH", 
    "SoftException", 
    "Type", 
    "TypeVar", 
    "_argsToLogID", 
    "_logErrorMessageFromArgs", 
    "absolute_import", 
    "condition", 
    "decorate", 
    "decorator", 
    "exposedtoclient", 
    "incrTickOverspends", 
    "inspect", 
    "limitExposedToClientCalls", 
    "logger", 
    "logging", 
    "noexcept", 
    "noexceptReturn", 
    "nofail", 
    "singleton", 
    "time", 
    "time_tracking", 
    "update_wrapper", 
    "wraps"
  ]
}

### wotdecorators.CRITICAL_ERROR

- Kind: function
- Signature: (msg, *kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wotdecorators.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### wotdecorators.Generic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### wotdecorators.IS_BASEAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### wotdecorators.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### wotdecorators.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### wotdecorators.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wotdecorators.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wotdecorators.LOG_TIME_WARNING

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wotdecorators.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### wotdecorators.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### wotdecorators.Type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

### wotdecorators.TypeVar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_get_type_vars"
  ], 
  "bases": [
    "typing._TypingBase"
  ]
}

### wotdecorators.TypeVar._get_type_vars

- Kind: method
- Signature: (self, tvars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wotdecorators.TypeVar"
}

### wotdecorators._argsToLogID

- Kind: function
- Signature: (args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wotdecorators._logErrorMessageFromArgs

- Kind: function
- Signature: (prefix, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wotdecorators.condition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wotdecorators.decorate

- Kind: function
- Signature: (func, dec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wotdecorators.decorator

- Kind: function
- Signature: (dec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wotdecorators.exposedtoclient

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wotdecorators.incrTickOverspends

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wotdecorators.limitExposedToClientCalls

- Kind: function
- Signature: (cooldown=0.09, periodLength=1.0, errorThreshold=1, storageAttr=__exposedCallsStorage__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wotdecorators.logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### wotdecorators.noexcept

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wotdecorators.noexceptReturn

- Kind: function
- Signature: (returnOnExcept)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wotdecorators.nofail

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wotdecorators.singleton

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wotdecorators.update_wrapper

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wotdecorators.wraps

- Kind: function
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

- wotdecorators.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- wotdecorators.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- wotdecorators.Generic — INHERITS → __builtin__.object (Runtime class __bases__)
- wotdecorators.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- wotdecorators.TypeVar — DECLARES_METHOD → wotdecorators.TypeVar._get_type_vars (Runtime class dictionary)
- wotdecorators.TypeVar — INHERITS → typing._TypingBase (Runtime class __bases__)
- wotdecorators.Type — INHERITS → typing.Generic (Runtime class __bases__)
- wotdecorators — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- wotdecorators — IMPORTS → logging (Runtime module namespace reference)
- wotdecorators — IMPORTS → py2to3.backport.inspect (Runtime module namespace reference)
- wotdecorators — IMPORTS → time (Runtime module namespace reference)
- wotdecorators — IMPORTS → time_tracking (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:30Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 12 relationships.
