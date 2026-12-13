# tutorial.data.hints runtime API

- Module: tutorial.data.hints
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:00Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### tutorial.data.hints

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "HintProps", 
    "HintsData", 
    "absolute_import", 
    "defaultdict", 
    "namedtuple", 
    "viewvalues"
  ]
}

### tutorial.data.hints.HintProps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

HintProps(uniqueID, hintID, itemID, text, hasBox, arrow, padding, updateRuntime, hideImmediately, checkViewArea)

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "arrow", 
    "checkViewArea", 
    "hasBox", 
    "hideImmediately", 
    "hintID", 
    "itemID", 
    "padding", 
    "text", 
    "uniqueID", 
    "updateRuntime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### tutorial.data.hints.HintProps._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HintProps object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HintProps object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.arrow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.checkViewArea

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.hasBox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.hideImmediately

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.hintID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.itemID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.padding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.text

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.updateRuntime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_delHints", 
    "addHint", 
    "getGuiFilePath", 
    "getHints", 
    "getHintsCount", 
    "hintsForItem", 
    "markAsShown", 
    "markHintsAsShown", 
    "setGuiFilePath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.hints.HintsData._delHints

- Kind: method
- Signature: (hintsList, ids)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.hints.HintsData"
}

### tutorial.data.hints.HintsData.addHint

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.hints.HintsData"
}

### tutorial.data.hints.HintsData.getGuiFilePath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.hints.HintsData"
}

### tutorial.data.hints.HintsData.getHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.hints.HintsData"
}

### tutorial.data.hints.HintsData.getHintsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.hints.HintsData"
}

### tutorial.data.hints.HintsData.hintsForItem

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.hints.HintsData"
}

### tutorial.data.hints.HintsData.markAsShown

- Kind: method
- Signature: (self, itemID, hintID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.hints.HintsData"
}

### tutorial.data.hints.HintsData.markHintsAsShown

- Kind: method
- Signature: (self, hintIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.hints.HintsData"
}

### tutorial.data.hints.HintsData.setGuiFilePath

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.hints.HintsData"
}

### tutorial.data.hints.defaultdict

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
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### tutorial.data.hints.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.data.hints.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- tutorial.data.hints.HintProps — DECLARES_METHOD → tutorial.data.hints.HintProps._asdict (Runtime class dictionary)
- tutorial.data.hints.HintProps — DECLARES_METHOD → tutorial.data.hints.HintProps._make (Runtime class dictionary)
- tutorial.data.hints.HintProps — DECLARES_METHOD → tutorial.data.hints.HintProps._replace (Runtime class dictionary)
- tutorial.data.hints.HintProps — DECLARES_PROPERTY → tutorial.data.hints.HintProps.arrow (Runtime property descriptor)
- tutorial.data.hints.HintProps — DECLARES_PROPERTY → tutorial.data.hints.HintProps.checkViewArea (Runtime property descriptor)
- tutorial.data.hints.HintProps — DECLARES_PROPERTY → tutorial.data.hints.HintProps.hasBox (Runtime property descriptor)
- tutorial.data.hints.HintProps — DECLARES_PROPERTY → tutorial.data.hints.HintProps.hideImmediately (Runtime property descriptor)
- tutorial.data.hints.HintProps — DECLARES_PROPERTY → tutorial.data.hints.HintProps.hintID (Runtime property descriptor)
- tutorial.data.hints.HintProps — DECLARES_PROPERTY → tutorial.data.hints.HintProps.itemID (Runtime property descriptor)
- tutorial.data.hints.HintProps — DECLARES_PROPERTY → tutorial.data.hints.HintProps.padding (Runtime property descriptor)
- tutorial.data.hints.HintProps — DECLARES_PROPERTY → tutorial.data.hints.HintProps.text (Runtime property descriptor)
- tutorial.data.hints.HintProps — DECLARES_PROPERTY → tutorial.data.hints.HintProps.uniqueID (Runtime property descriptor)
- tutorial.data.hints.HintProps — DECLARES_PROPERTY → tutorial.data.hints.HintProps.updateRuntime (Runtime property descriptor)
- tutorial.data.hints.HintProps — INHERITS → __builtin__.tuple (Runtime class __bases__)
- tutorial.data.hints.HintsData — DECLARES_METHOD → tutorial.data.hints.HintsData._delHints (Runtime class dictionary)
- tutorial.data.hints.HintsData — DECLARES_METHOD → tutorial.data.hints.HintsData.addHint (Runtime class dictionary)
- tutorial.data.hints.HintsData — DECLARES_METHOD → tutorial.data.hints.HintsData.getGuiFilePath (Runtime class dictionary)
- tutorial.data.hints.HintsData — DECLARES_METHOD → tutorial.data.hints.HintsData.getHints (Runtime class dictionary)
- tutorial.data.hints.HintsData — DECLARES_METHOD → tutorial.data.hints.HintsData.getHintsCount (Runtime class dictionary)
- tutorial.data.hints.HintsData — DECLARES_METHOD → tutorial.data.hints.HintsData.hintsForItem (Runtime class dictionary)
- tutorial.data.hints.HintsData — DECLARES_METHOD → tutorial.data.hints.HintsData.markAsShown (Runtime class dictionary)
- tutorial.data.hints.HintsData — DECLARES_METHOD → tutorial.data.hints.HintsData.markHintsAsShown (Runtime class dictionary)
- tutorial.data.hints.HintsData — DECLARES_METHOD → tutorial.data.hints.HintsData.setGuiFilePath (Runtime class dictionary)
- tutorial.data.hints.HintsData — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.data.hints.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:00Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 25 relationships.
