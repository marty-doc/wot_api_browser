# messenger.gui.entry_decorator runtime API

- Module: messenger.gui.entry_decorator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:15Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### messenger.gui.entry_decorator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "GUIDecorator", 
    "GUI_FORCED_CLOSE_ON_LOGIN", 
    "IGUIEntry", 
    "IGUIEntryDecorator", 
    "MESSENGER_SCOPE", 
    "_EntriesCollection", 
    "_UnknownGUIEntry", 
    "absolute_import", 
    "defaultdict", 
    "setGUIEntries", 
    "viewvalues"
  ]
}

### messenger.gui.entry_decorator.GUIDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_GUIDecorator__current", 
    "addClientMessage", 
    "channelsCtrl", 
    "clear", 
    "close", 
    "getEntry", 
    "handleKey", 
    "init", 
    "invoke", 
    "isFocused", 
    "setEntry", 
    "show", 
    "switch"
  ], 
  "bases": [
    "messenger.gui.interfaces.IGUIEntryDecorator"
  ]
}

### messenger.gui.entry_decorator.GUIDecorator._GUIDecorator__current

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.GUIDecorator.addClientMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "isCurrentPlayer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.GUIDecorator.channelsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator"
}

### messenger.gui.entry_decorator.GUIDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.GUIDecorator.close

- Kind: method
- Signature: (self, nextScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nextScope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.GUIDecorator.getEntry

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.GUIDecorator.handleKey

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.GUIDecorator.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.GUIDecorator.invoke

- Kind: method
- Signature: (self, method, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.gui.entry_decorator.GUIDecorator.isFocused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.GUIDecorator.setEntry

- Kind: method
- Signature: (self, scope, entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "scope", 
      "entry"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.GUIDecorator.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.GUIDecorator.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.GUIDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/entry_decorator.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.IGUIEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addClientMessage", 
    "channelsCtrl", 
    "clear", 
    "close", 
    "handleKey", 
    "init", 
    "invoke", 
    "isFocused", 
    "show"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.entry_decorator.IGUIEntry.addClientMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "isCurrentPlayer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.IGUIEntry.channelsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry"
}

### messenger.gui.entry_decorator.IGUIEntry.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.IGUIEntry.close

- Kind: method
- Signature: (self, nextScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nextScope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.IGUIEntry.handleKey

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.IGUIEntry.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.IGUIEntry.invoke

- Kind: method
- Signature: (self, method, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.gui.entry_decorator.IGUIEntry.isFocused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.IGUIEntry.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.IGUIEntryDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getEntry", 
    "setEntry", 
    "switch"
  ], 
  "bases": [
    "messenger.gui.interfaces.IGUIEntry"
  ]
}

### messenger.gui.entry_decorator.IGUIEntryDecorator.getEntry

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntryDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.IGUIEntryDecorator.setEntry

- Kind: method
- Signature: (self, scope, entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntryDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "scope", 
      "entry"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.IGUIEntryDecorator.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.entry_decorator.IGUIEntryDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.MESSENGER_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY", 
    "LOGIN", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.entry_decorator._EntriesCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "collections.defaultdict"
  ]
}

### messenger.gui.entry_decorator._UnknownGUIEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.gui.interfaces.IGUIEntry"
  ]
}

### messenger.gui.entry_decorator.defaultdict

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

### messenger.gui.entry_decorator.setGUIEntries

- Kind: function
- Signature: (decorator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "decorator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/__init__.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.entry_decorator.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.entry_decorator.GUIDecorator — DECLARES_METHOD → messenger.gui.entry_decorator.GUIDecorator._GUIDecorator__current (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator — DECLARES_METHOD → messenger.gui.entry_decorator.GUIDecorator.addClientMessage (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator — DECLARES_METHOD → messenger.gui.entry_decorator.GUIDecorator.clear (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator — DECLARES_METHOD → messenger.gui.entry_decorator.GUIDecorator.close (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator — DECLARES_METHOD → messenger.gui.entry_decorator.GUIDecorator.getEntry (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator — DECLARES_METHOD → messenger.gui.entry_decorator.GUIDecorator.handleKey (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator — DECLARES_METHOD → messenger.gui.entry_decorator.GUIDecorator.init (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator — DECLARES_METHOD → messenger.gui.entry_decorator.GUIDecorator.invoke (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator — DECLARES_METHOD → messenger.gui.entry_decorator.GUIDecorator.isFocused (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator — DECLARES_METHOD → messenger.gui.entry_decorator.GUIDecorator.setEntry (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator — DECLARES_METHOD → messenger.gui.entry_decorator.GUIDecorator.show (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator — DECLARES_METHOD → messenger.gui.entry_decorator.GUIDecorator.switch (Runtime class dictionary)
- messenger.gui.entry_decorator.GUIDecorator — DECLARES_PROPERTY → messenger.gui.entry_decorator.GUIDecorator.channelsCtrl (Runtime property descriptor)
- messenger.gui.entry_decorator.GUIDecorator — INHERITS → messenger.gui.interfaces.IGUIEntryDecorator (Runtime class __bases__)
- messenger.gui.entry_decorator.IGUIEntryDecorator — DECLARES_METHOD → messenger.gui.entry_decorator.IGUIEntryDecorator.getEntry (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntryDecorator — DECLARES_METHOD → messenger.gui.entry_decorator.IGUIEntryDecorator.setEntry (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntryDecorator — DECLARES_METHOD → messenger.gui.entry_decorator.IGUIEntryDecorator.switch (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntryDecorator — INHERITS → messenger.gui.interfaces.IGUIEntry (Runtime class __bases__)
- messenger.gui.entry_decorator.IGUIEntry — DECLARES_METHOD → messenger.gui.entry_decorator.IGUIEntry.addClientMessage (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntry — DECLARES_METHOD → messenger.gui.entry_decorator.IGUIEntry.clear (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntry — DECLARES_METHOD → messenger.gui.entry_decorator.IGUIEntry.close (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntry — DECLARES_METHOD → messenger.gui.entry_decorator.IGUIEntry.handleKey (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntry — DECLARES_METHOD → messenger.gui.entry_decorator.IGUIEntry.init (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntry — DECLARES_METHOD → messenger.gui.entry_decorator.IGUIEntry.invoke (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntry — DECLARES_METHOD → messenger.gui.entry_decorator.IGUIEntry.isFocused (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntry — DECLARES_METHOD → messenger.gui.entry_decorator.IGUIEntry.show (Runtime class dictionary)
- messenger.gui.entry_decorator.IGUIEntry — DECLARES_PROPERTY → messenger.gui.entry_decorator.IGUIEntry.channelsCtrl (Runtime property descriptor)
- messenger.gui.entry_decorator.IGUIEntry — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.entry_decorator.MESSENGER_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.entry_decorator._EntriesCollection — INHERITS → collections.defaultdict (Runtime class __bases__)
- messenger.gui.entry_decorator._UnknownGUIEntry — INHERITS → messenger.gui.interfaces.IGUIEntry (Runtime class __bases__)
- messenger.gui.entry_decorator.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:15Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 32 relationships.
