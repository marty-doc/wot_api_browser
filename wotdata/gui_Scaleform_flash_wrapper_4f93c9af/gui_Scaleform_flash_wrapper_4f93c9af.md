# gui.Scaleform.flash_wrapper runtime API

- Module: gui.Scaleform.flash_wrapper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:54Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.Scaleform.flash_wrapper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Flash", 
    "FlashComponentWrapper", 
    "GUI", 
    "InputKeyMode", 
    "SCALEFORM_SWF_PATH_V3", 
    "_DEFAULT_FLASH_COMPONENT_CLASS", 
    "_ExternalInterfaceObj", 
    "_logger", 
    "absolute_import", 
    "defaultdict", 
    "json", 
    "logging", 
    "weakref"
  ]
}

### gui.Scaleform.flash_wrapper.Flash

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.flash_wrapper.FlashComponentWrapper"
  ]
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_FlashComponentWrapper__doActivate", 
    "active", 
    "addExternalCallback", 
    "addExternalCallbacks", 
    "afterCreate", 
    "beforeDelete", 
    "close", 
    "component", 
    "createComponent", 
    "getMember", 
    "handleExternalInterfaceCallback", 
    "isActive", 
    "isVisible", 
    "movie", 
    "moviePath", 
    "movieUid", 
    "removeAllCallbacks", 
    "removeExternalCallback", 
    "removeExternalCallbacks", 
    "setVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper._FlashComponentWrapper__doActivate

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/flash_wrapper.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.active

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/flash_wrapper.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.addExternalCallback

- Kind: method
- Signature: (self, command, function)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "command", 
      "function"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/flash_wrapper.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.addExternalCallbacks

- Kind: method
- Signature: (self, commands)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "commands"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/flash_wrapper.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.afterCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/flash_wrapper.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.beforeDelete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/flash_wrapper.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/flash_wrapper.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.component

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper"
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.createComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "swf", 
      "className", 
      "args", 
      "path"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "Flash", 
      "", 
      "gui/flash"
    ], 
    "filename": "scripts/client/gui/Scaleform/flash_wrapper.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.getMember

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/flash_wrapper.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.handleExternalInterfaceCallback

- Kind: method
- Signature: (self, command, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "command", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/flash_wrapper.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper"
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/flash_wrapper.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.movie

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper"
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.moviePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper"
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.movieUid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper"
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.removeAllCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/flash_wrapper.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.removeExternalCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "command", 
      "function"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/flash_wrapper.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.removeExternalCallbacks

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/flash_wrapper.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.flash_wrapper.FlashComponentWrapper.setVisible

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/flash_wrapper.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.flash_wrapper.InputKeyMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT", 
    "IGNORE_RESULT", 
    "NO_HANDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.flash_wrapper.SCALEFORM_SWF_PATH_V3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.flash_wrapper._DEFAULT_FLASH_COMPONENT_CLASS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.flash_wrapper._ExternalInterfaceObj

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.flash_wrapper._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.flash_wrapper.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.flash_wrapper.FlashComponentWrapper._FlashComponentWrapper__doActivate (Runtime class dictionary)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.flash_wrapper.FlashComponentWrapper.active (Runtime class dictionary)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.flash_wrapper.FlashComponentWrapper.addExternalCallback (Runtime class dictionary)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.flash_wrapper.FlashComponentWrapper.addExternalCallbacks (Runtime class dictionary)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.flash_wrapper.FlashComponentWrapper.afterCreate (Runtime class dictionary)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.flash_wrapper.FlashComponentWrapper.beforeDelete (Runtime class dictionary)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.flash_wrapper.FlashComponentWrapper.close (Runtime class dictionary)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.flash_wrapper.FlashComponentWrapper.createComponent (Runtime class dictionary)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.flash_wrapper.FlashComponentWrapper.getMember (Runtime class dictionary)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.flash_wrapper.FlashComponentWrapper.handleExternalInterfaceCallback (Runtime class dictionary)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.flash_wrapper.FlashComponentWrapper.isVisible (Runtime class dictionary)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.flash_wrapper.FlashComponentWrapper.removeAllCallbacks (Runtime class dictionary)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.flash_wrapper.FlashComponentWrapper.removeExternalCallback (Runtime class dictionary)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.flash_wrapper.FlashComponentWrapper.removeExternalCallbacks (Runtime class dictionary)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.flash_wrapper.FlashComponentWrapper.setVisible (Runtime class dictionary)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_PROPERTY → gui.Scaleform.flash_wrapper.FlashComponentWrapper.component (Runtime property descriptor)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_PROPERTY → gui.Scaleform.flash_wrapper.FlashComponentWrapper.isActive (Runtime property descriptor)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_PROPERTY → gui.Scaleform.flash_wrapper.FlashComponentWrapper.movie (Runtime property descriptor)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_PROPERTY → gui.Scaleform.flash_wrapper.FlashComponentWrapper.moviePath (Runtime property descriptor)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — DECLARES_PROPERTY → gui.Scaleform.flash_wrapper.FlashComponentWrapper.movieUid (Runtime property descriptor)
- gui.Scaleform.flash_wrapper.FlashComponentWrapper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.flash_wrapper.Flash — INHERITS → gui.Scaleform.flash_wrapper.FlashComponentWrapper (Runtime class __bases__)
- gui.Scaleform.flash_wrapper.InputKeyMode — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.flash_wrapper._ExternalInterfaceObj — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.flash_wrapper.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.flash_wrapper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.flash_wrapper — IMPORTS → GUI (Runtime module namespace reference)
- gui.Scaleform.flash_wrapper — IMPORTS → json (Runtime module namespace reference)
- gui.Scaleform.flash_wrapper — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.flash_wrapper — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:54Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 30 relationships.
