# advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model runtime API

- Module: advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:46Z
- Symbols: 139
- Resources: 0

## Runtime symbols

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AdventCalendarEvents", 
    "Array", 
    "DoorViewModel", 
    "Enum", 
    "MainViewModel", 
    "ProgressionRewardsViewModel", 
    "StatePhase", 
    "TooltipConstants", 
    "ViewModel"
  ]
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getEventType", 
    "getPayload", 
    "setEventType", 
    "setPayload"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/components/advent_calendar_events.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents.getEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/components/advent_calendar_events.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents.getPayload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/components/advent_calendar_events.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents.setEventType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/components/advent_calendar_events.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents.setPayload

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/components/advent_calendar_events.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.addArray

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.addBool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.addMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.addNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.addReal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.addResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.addString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.addViewModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.getValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.remove

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.removeValues

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "capacity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getDayId", 
    "getDoorState", 
    "getIsEnoughResources", 
    "getMark", 
    "getOpenAnimationRequired", 
    "getOpenTimeStamp", 
    "getPrice", 
    "setDayId", 
    "setDoorState", 
    "setIsEnoughResources", 
    "setMark", 
    "setOpenAnimationRequired", 
    "setOpenTimeStamp", 
    "setPrice"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.getDayId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.getDoorState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.getIsEnoughResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.getMark

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.getOpenAnimationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.getOpenTimeStamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.setDayId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.setDoorState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.setIsEnoughResources

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.setMark

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.setOpenAnimationRequired

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.setOpenTimeStamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.setPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "_initialize", 
    "event", 
    "getBalanceCurrencyValue", 
    "getBalancePluginPath", 
    "getCurrencyIcon", 
    "getCurrencyName", 
    "getCurrencyTooltipId", 
    "getDoorOpenBlocked", 
    "getDoors", 
    "getDoorsType", 
    "getEventType", 
    "getIsAnimationEnabled", 
    "getIsBalancePanelVisible", 
    "getIsCalendarCompleted", 
    "getIsIntroScreenVisible", 
    "getIsWalletAvailable", 
    "getPostEventEndDate", 
    "getPostEventStartDate", 
    "getProgressionRewardsType", 
    "getShowBlur", 
    "getStartTime", 
    "getStatePhase", 
    "getSubTitle", 
    "onAnimationCompleted", 
    "onClose", 
    "onInfoClick", 
    "onOpenDoorAnimEnded", 
    "onOpenDoorAnimStarted", 
    "onOpenDownloadLink", 
    "onShowPurchaseDialog", 
    "progressionRewards", 
    "setBalanceCurrencyValue", 
    "setBalancePluginPath", 
    "setCurrencyIcon", 
    "setCurrencyName", 
    "setCurrencyTooltipId", 
    "setDoorOpenBlocked", 
    "setDoors", 
    "setIsAnimationEnabled", 
    "setIsBalancePanelVisible", 
    "setIsCalendarCompleted", 
    "setIsIntroScreenVisible", 
    "setIsWalletAvailable", 
    "setPostEventEndDate", 
    "setPostEventStartDate", 
    "setShowBlur", 
    "setStartTime", 
    "setStatePhase", 
    "setSubTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.event

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel"
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getBalanceCurrencyValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getBalancePluginPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getCurrencyIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getCurrencyName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getCurrencyTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getDoorOpenBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getDoors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getDoorsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getEventType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getIsAnimationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getIsBalancePanelVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getIsCalendarCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getIsIntroScreenVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getIsWalletAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getPostEventEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getPostEventStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getProgressionRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getShowBlur

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getStatePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getSubTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.progressionRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel"
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setBalanceCurrencyValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setBalancePluginPath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setCurrencyIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setCurrencyName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setCurrencyTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setDoorOpenBlocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setDoors

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setIsAnimationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setIsBalancePanelVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setIsCalendarCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setIsIntroScreenVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setIsWalletAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setPostEventEndDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setPostEventStartDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setShowBlur

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setStartTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setStatePhase

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setSubTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsCompleted", 
    "getRewards", 
    "getRewardsType", 
    "onProgressionRewardCompleted", 
    "setIsCompleted", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/progression_rewards_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel.getIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/progression_rewards_view_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/progression_rewards_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/progression_rewards_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel.setIsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/progression_rewards_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/progression_rewards_view_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.StatePhase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE_PHASE", 
    "POST_ACTIVE_PHASE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.TooltipConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LOOTBOX", 
    "NOT_ENOUGH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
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

- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents.getEventType (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents.getPayload (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents.setEventType (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents.setPayload (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.AdventCalendarEvents — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.addArray (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.addBool (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.addMap (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.addNumber (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.addReal (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.addResource (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.addString (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.addViewModel (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.clear (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.getValue (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.invalidate (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.remove (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.removeValues (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.reserve (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.setArray (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.setBool (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.setMap (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.setNumber (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.setReal (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.setResource (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.setString (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.setViewModel (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array.transaction (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Array — INHERITS → typing.Iterable (Runtime class __bases__)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.getDayId (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.getDoorState (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.getIsEnoughResources (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.getMark (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.getOpenAnimationRequired (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.getOpenTimeStamp (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.getPrice (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.setDayId (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.setDoorState (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.setIsEnoughResources (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.setMark (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.setOpenAnimationRequired (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.setOpenTimeStamp (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel.setPrice (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.DoorViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Enum — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Enum._convert (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getBalanceCurrencyValue (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getBalancePluginPath (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getCurrencyIcon (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getCurrencyName (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getCurrencyTooltipId (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getDoorOpenBlocked (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getDoors (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getDoorsType (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getEventType (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getIsAnimationEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getIsBalancePanelVisible (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getIsCalendarCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getIsIntroScreenVisible (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getIsWalletAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getPostEventEndDate (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getPostEventStartDate (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getProgressionRewardsType (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getShowBlur (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getStartTime (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getStatePhase (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.getSubTitle (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setBalanceCurrencyValue (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setBalancePluginPath (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setCurrencyIcon (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setCurrencyName (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setCurrencyTooltipId (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setDoorOpenBlocked (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setDoors (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setIsAnimationEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setIsBalancePanelVisible (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setIsCalendarCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setIsIntroScreenVisible (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setIsWalletAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setPostEventEndDate (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setPostEventStartDate (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setShowBlur (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setStartTime (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setStatePhase (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.setSubTitle (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_PROPERTY → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.event (Runtime property descriptor)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — DECLARES_PROPERTY → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel.progressionRewards (Runtime property descriptor)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.MainViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel.getIsCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel.getRewards (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel.getRewardsType (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel.setIsCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel.setRewards (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ProgressionRewardsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.StatePhase — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.TooltipConstants — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addArrayProperty (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addBoolProperty (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addCommand (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addMapProperty (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addNumberProperty (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addProperty (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addRealProperty (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addResourceProperty (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addStringProperty (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._addViewProperty (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getArray (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getBool (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getMap (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getNumber (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getReal (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getResource (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getString (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getValue (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getView (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._getViewModel (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setArray (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setBool (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setMap (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setNumber (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setReal (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setResource (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setString (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setValue (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setView (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel._setViewModel (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel.commit (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel.hold (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel.rollback (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — DECLARES_METHOD → advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel.transaction (Runtime class dictionary)
- advent_calendar.gui.impl.gen.view_models.views.lobby.main_view_model.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:46Z | runtime_introspection | Read-only REPL inventory: 139 symbols and 138 relationships.
