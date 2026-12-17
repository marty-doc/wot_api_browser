# advent_calendar.helpers.server_settings runtime API

- Module: advent_calendar.helpers.server_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:00Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### advent_calendar.helpers.server_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AdventCalendarConfig", 
    "absolute_import", 
    "namedtuple"
  ]
}

### advent_calendar.helpers.server_settings.AdventCalendarConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "asDict", 
    "doorsCount", 
    "isSpecialDay", 
    "replace"
  ], 
  "bases": [
    "advent_calendar.helpers.server_settings.AdventCalendarConfig"
  ]
}

### advent_calendar.helpers.server_settings.AdventCalendarConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.helpers.server_settings.AdventCalendarConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/helpers/server_settings.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.helpers.server_settings.AdventCalendarConfig.doorsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.helpers.server_settings.AdventCalendarConfig"
}

### advent_calendar.helpers.server_settings.AdventCalendarConfig.isSpecialDay

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.helpers.server_settings.AdventCalendarConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dayId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/helpers/server_settings.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.helpers.server_settings.AdventCalendarConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.helpers.server_settings.AdventCalendarConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/helpers/server_settings.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.helpers.server_settings.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advent_calendar.helpers.server_settings.AdventCalendarConfig — DECLARES_METHOD → advent_calendar.helpers.server_settings.AdventCalendarConfig.asDict (Runtime class dictionary)
- advent_calendar.helpers.server_settings.AdventCalendarConfig — DECLARES_METHOD → advent_calendar.helpers.server_settings.AdventCalendarConfig.isSpecialDay (Runtime class dictionary)
- advent_calendar.helpers.server_settings.AdventCalendarConfig — DECLARES_METHOD → advent_calendar.helpers.server_settings.AdventCalendarConfig.replace (Runtime class dictionary)
- advent_calendar.helpers.server_settings.AdventCalendarConfig — DECLARES_PROPERTY → advent_calendar.helpers.server_settings.AdventCalendarConfig.doorsCount (Runtime property descriptor)
- advent_calendar.helpers.server_settings.AdventCalendarConfig — INHERITS → advent_calendar.helpers.server_settings.AdventCalendarConfig (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:00Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 5 relationships.
