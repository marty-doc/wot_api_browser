# gui.server_events.personal_progress.visitors runtime API

- Module: gui.server_events.personal_progress.visitors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:28Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.server_events.personal_progress.visitors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BinaryProgressVisitor", 
    "CounterProgressVisitor", 
    "LimiterProgressVisitor", 
    "LobbyValueProgressVisitor", 
    "PROGRESS_TEMPLATE", 
    "TimerProgressVisitor", 
    "ValueLikeBinaryProgressVisitor", 
    "ValueProgressVisitor", 
    "WrapperInfo", 
    "WrappersVisitor", 
    "metrics_wrappers", 
    "namedtuple", 
    "typing"
  ]
}

### gui.server_events.personal_progress.visitors.BinaryProgressVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getWrappers", 
    "isSuitableForProgress"
  ], 
  "bases": [
    "gui.server_events.personal_progress.visitors.WrappersVisitor"
  ]
}

### gui.server_events.personal_progress.visitors.BinaryProgressVisitor.getWrappers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.BinaryProgressVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/visitors.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.visitors.BinaryProgressVisitor.isSuitableForProgress

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.BinaryProgressVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/visitors.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.visitors.CounterProgressVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getWrappers", 
    "isSuitableForProgress"
  ], 
  "bases": [
    "gui.server_events.personal_progress.visitors.WrappersVisitor"
  ]
}

### gui.server_events.personal_progress.visitors.CounterProgressVisitor.getWrappers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.CounterProgressVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/visitors.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.visitors.CounterProgressVisitor.isSuitableForProgress

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.CounterProgressVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/visitors.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.visitors.LimiterProgressVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getWrappers", 
    "isSuitableForProgress"
  ], 
  "bases": [
    "gui.server_events.personal_progress.visitors.WrappersVisitor"
  ]
}

### gui.server_events.personal_progress.visitors.LimiterProgressVisitor.getWrappers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.LimiterProgressVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/visitors.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.visitors.LimiterProgressVisitor.isSuitableForProgress

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.LimiterProgressVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/visitors.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.visitors.LobbyValueProgressVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isSuitableForProgress"
  ], 
  "bases": [
    "gui.server_events.personal_progress.visitors.ValueProgressVisitor"
  ]
}

### gui.server_events.personal_progress.visitors.LobbyValueProgressVisitor.isSuitableForProgress

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.LobbyValueProgressVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/visitors.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.visitors.PROGRESS_TEMPLATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BIATHLON", 
    "BINARY", 
    "COUNTER", 
    "VALUE"
  ], 
  "bases": []
}

### gui.server_events.personal_progress.visitors.TimerProgressVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getWrappers", 
    "isSuitableForProgress"
  ], 
  "bases": [
    "gui.server_events.personal_progress.visitors.WrappersVisitor"
  ]
}

### gui.server_events.personal_progress.visitors.TimerProgressVisitor.getWrappers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.TimerProgressVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/visitors.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.visitors.TimerProgressVisitor.isSuitableForProgress

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.TimerProgressVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/visitors.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getWrappers", 
    "isSuitableForProgress"
  ], 
  "bases": [
    "gui.server_events.personal_progress.visitors.WrappersVisitor"
  ]
}

### gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor.getWrappers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/visitors.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor.isSuitableForProgress

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/visitors.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.visitors.ValueProgressVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getWrappers", 
    "isSuitableForProgress"
  ], 
  "bases": [
    "gui.server_events.personal_progress.visitors.WrappersVisitor"
  ]
}

### gui.server_events.personal_progress.visitors.ValueProgressVisitor.getWrappers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.ValueProgressVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/visitors.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.visitors.ValueProgressVisitor.isSuitableForProgress

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.ValueProgressVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/visitors.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.visitors.WrapperInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

WrapperInfo(wrapper, isTopMetric)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isTopMetric", 
    "wrapper"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.server_events.personal_progress.visitors.WrapperInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.WrapperInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.visitors.WrapperInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new WrapperInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.WrapperInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.visitors.WrapperInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new WrapperInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.WrapperInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.server_events.personal_progress.visitors.WrapperInfo.isTopMetric

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_progress.visitors.WrapperInfo"
}

### gui.server_events.personal_progress.visitors.WrapperInfo.wrapper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_progress.visitors.WrapperInfo"
}

### gui.server_events.personal_progress.visitors.WrappersVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getWrappers", 
    "isSuitableForProgress"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.personal_progress.visitors.WrappersVisitor.getWrappers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.WrappersVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/visitors.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.visitors.WrappersVisitor.isSuitableForProgress

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.visitors.WrappersVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/visitors.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.visitors.namedtuple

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

- gui.server_events.personal_progress.visitors.BinaryProgressVisitor — DECLARES_METHOD → gui.server_events.personal_progress.visitors.BinaryProgressVisitor.getWrappers (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.BinaryProgressVisitor — DECLARES_METHOD → gui.server_events.personal_progress.visitors.BinaryProgressVisitor.isSuitableForProgress (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.BinaryProgressVisitor — INHERITS → gui.server_events.personal_progress.visitors.WrappersVisitor (Runtime class __bases__)
- gui.server_events.personal_progress.visitors.CounterProgressVisitor — DECLARES_METHOD → gui.server_events.personal_progress.visitors.CounterProgressVisitor.getWrappers (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.CounterProgressVisitor — DECLARES_METHOD → gui.server_events.personal_progress.visitors.CounterProgressVisitor.isSuitableForProgress (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.CounterProgressVisitor — INHERITS → gui.server_events.personal_progress.visitors.WrappersVisitor (Runtime class __bases__)
- gui.server_events.personal_progress.visitors.LimiterProgressVisitor — DECLARES_METHOD → gui.server_events.personal_progress.visitors.LimiterProgressVisitor.getWrappers (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.LimiterProgressVisitor — DECLARES_METHOD → gui.server_events.personal_progress.visitors.LimiterProgressVisitor.isSuitableForProgress (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.LimiterProgressVisitor — INHERITS → gui.server_events.personal_progress.visitors.WrappersVisitor (Runtime class __bases__)
- gui.server_events.personal_progress.visitors.LobbyValueProgressVisitor — DECLARES_METHOD → gui.server_events.personal_progress.visitors.LobbyValueProgressVisitor.isSuitableForProgress (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.LobbyValueProgressVisitor — INHERITS → gui.server_events.personal_progress.visitors.ValueProgressVisitor (Runtime class __bases__)
- gui.server_events.personal_progress.visitors.TimerProgressVisitor — DECLARES_METHOD → gui.server_events.personal_progress.visitors.TimerProgressVisitor.getWrappers (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.TimerProgressVisitor — DECLARES_METHOD → gui.server_events.personal_progress.visitors.TimerProgressVisitor.isSuitableForProgress (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.TimerProgressVisitor — INHERITS → gui.server_events.personal_progress.visitors.WrappersVisitor (Runtime class __bases__)
- gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor — DECLARES_METHOD → gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor.getWrappers (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor — DECLARES_METHOD → gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor.isSuitableForProgress (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor — INHERITS → gui.server_events.personal_progress.visitors.WrappersVisitor (Runtime class __bases__)
- gui.server_events.personal_progress.visitors.ValueProgressVisitor — DECLARES_METHOD → gui.server_events.personal_progress.visitors.ValueProgressVisitor.getWrappers (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.ValueProgressVisitor — DECLARES_METHOD → gui.server_events.personal_progress.visitors.ValueProgressVisitor.isSuitableForProgress (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.ValueProgressVisitor — INHERITS → gui.server_events.personal_progress.visitors.WrappersVisitor (Runtime class __bases__)
- gui.server_events.personal_progress.visitors.WrapperInfo — DECLARES_METHOD → gui.server_events.personal_progress.visitors.WrapperInfo._asdict (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.WrapperInfo — DECLARES_METHOD → gui.server_events.personal_progress.visitors.WrapperInfo._make (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.WrapperInfo — DECLARES_METHOD → gui.server_events.personal_progress.visitors.WrapperInfo._replace (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.WrapperInfo — DECLARES_PROPERTY → gui.server_events.personal_progress.visitors.WrapperInfo.isTopMetric (Runtime property descriptor)
- gui.server_events.personal_progress.visitors.WrapperInfo — DECLARES_PROPERTY → gui.server_events.personal_progress.visitors.WrapperInfo.wrapper (Runtime property descriptor)
- gui.server_events.personal_progress.visitors.WrapperInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.server_events.personal_progress.visitors.WrappersVisitor — DECLARES_METHOD → gui.server_events.personal_progress.visitors.WrappersVisitor.getWrappers (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.WrappersVisitor — DECLARES_METHOD → gui.server_events.personal_progress.visitors.WrappersVisitor.isSuitableForProgress (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.WrappersVisitor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.visitors — IMPORTS → gui.server_events.personal_progress.metrics_wrappers (Runtime module namespace reference)
- gui.server_events.personal_progress.visitors — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:28Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 31 relationships.
