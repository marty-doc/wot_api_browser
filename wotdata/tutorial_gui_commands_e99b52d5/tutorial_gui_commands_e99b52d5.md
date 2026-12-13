# tutorial.gui.commands runtime API

- Module: tutorial.gui.commands
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:01Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### tutorial.gui.commands

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "GUICommand", 
    "GUICommandsFactory", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "_PyDummyMethod", 
    "_PyInvokeMethod", 
    "_PyNoGuiInvokeMethod", 
    "absolute_import", 
    "g_tutorialWeaver", 
    "types"
  ]
}

### tutorial.gui.commands.GUICommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "invoke"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.commands.GUICommand.invoke

- Kind: method
- Signature: (self, gui, cmdData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.commands.GUICommand"
}

### tutorial.gui.commands.GUICommandsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_factory", 
    "invoke"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.commands.GUICommandsFactory._factory

- Kind: method
- Signature: (self, cmdType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.commands.GUICommandsFactory"
}

### tutorial.gui.commands.GUICommandsFactory.invoke

- Kind: method
- Signature: (self, root, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.commands.GUICommandsFactory"
}

### tutorial.gui.commands.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.gui.commands.LOG_ERROR

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.gui.commands._PyDummyMethod

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "invoke"
  ], 
  "bases": [
    "tutorial.gui.commands.GUICommand"
  ]
}

### tutorial.gui.commands._PyDummyMethod.invoke

- Kind: method
- Signature: (self, gui, cmdData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.commands._PyDummyMethod"
}

### tutorial.gui.commands._PyInvokeMethod

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_py_searchMethod", 
    "invoke"
  ], 
  "bases": [
    "tutorial.gui.commands.GUICommand"
  ]
}

### tutorial.gui.commands._PyInvokeMethod._py_searchMethod

- Kind: method
- Signature: (self, gui, cmdData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.commands._PyInvokeMethod"
}

### tutorial.gui.commands._PyInvokeMethod.invoke

- Kind: method
- Signature: (self, gui, cmdData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.commands._PyInvokeMethod"
}

### tutorial.gui.commands._PyNoGuiInvokeMethod

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "invoke"
  ], 
  "bases": [
    "tutorial.gui.commands.GUICommand"
  ]
}

### tutorial.gui.commands._PyNoGuiInvokeMethod.invoke

- Kind: method
- Signature: (self, _, cmdData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.commands._PyNoGuiInvokeMethod"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.gui.commands.GUICommandsFactory — DECLARES_METHOD → tutorial.gui.commands.GUICommandsFactory._factory (Runtime class dictionary)
- tutorial.gui.commands.GUICommandsFactory — DECLARES_METHOD → tutorial.gui.commands.GUICommandsFactory.invoke (Runtime class dictionary)
- tutorial.gui.commands.GUICommandsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.commands.GUICommand — DECLARES_METHOD → tutorial.gui.commands.GUICommand.invoke (Runtime class dictionary)
- tutorial.gui.commands.GUICommand — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.commands._PyDummyMethod — DECLARES_METHOD → tutorial.gui.commands._PyDummyMethod.invoke (Runtime class dictionary)
- tutorial.gui.commands._PyDummyMethod — INHERITS → tutorial.gui.commands.GUICommand (Runtime class __bases__)
- tutorial.gui.commands._PyInvokeMethod — DECLARES_METHOD → tutorial.gui.commands._PyInvokeMethod._py_searchMethod (Runtime class dictionary)
- tutorial.gui.commands._PyInvokeMethod — DECLARES_METHOD → tutorial.gui.commands._PyInvokeMethod.invoke (Runtime class dictionary)
- tutorial.gui.commands._PyInvokeMethod — INHERITS → tutorial.gui.commands.GUICommand (Runtime class __bases__)
- tutorial.gui.commands._PyNoGuiInvokeMethod — DECLARES_METHOD → tutorial.gui.commands._PyNoGuiInvokeMethod.invoke (Runtime class dictionary)
- tutorial.gui.commands._PyNoGuiInvokeMethod — INHERITS → tutorial.gui.commands.GUICommand (Runtime class __bases__)
- tutorial.gui.commands — IMPORTS → types (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:01Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 13 relationships.
