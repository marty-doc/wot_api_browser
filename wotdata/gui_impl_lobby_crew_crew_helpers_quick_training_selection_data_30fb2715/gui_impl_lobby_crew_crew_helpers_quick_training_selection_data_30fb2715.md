# gui.impl.lobby.crew.crew_helpers.quick_training_selection_data runtime API

- Module: gui.impl.lobby.crew.crew_helpers.quick_training_selection_data
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:49Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COUNT_KEY", 
    "IS_PERSONAL_KEY", 
    "QuickTrainingSelectionData", 
    "typing"
  ]
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.COUNT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.IS_PERSONAL_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_aquiringCommonXp", 
    "_aquiringPersonalXp", 
    "_freeXP", 
    "_preSelectedBookId", 
    "_preSelectedCommonXp", 
    "_preSelectedFreeXp", 
    "_preSelectedPersonalXp", 
    "_selectedBooks", 
    "books", 
    "clear", 
    "clearPreSelected", 
    "freeXp", 
    "getAcquiringBooksXpValues", 
    "getAllAquiringBooksXpValue", 
    "getBookCountById", 
    "getPersonalBookId", 
    "hasAnyBook", 
    "hasCommonBook", 
    "hasPersonalBook", 
    "isBookPreSelecteed", 
    "preSelectedFreeXp", 
    "setBook", 
    "setFreeXpFromPreSelected", 
    "setPreSelectedBook", 
    "setPreSelectedFreeXp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.books

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData"
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.clearPreSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.freeXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData"
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.getAcquiringBooksXpValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.getAllAquiringBooksXpValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.getBookCountById

- Kind: method
- Signature: (self, bookId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bookId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.getPersonalBookId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.hasAnyBook

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData"
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.hasCommonBook

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData"
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.hasPersonalBook

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData"
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.isBookPreSelecteed

- Kind: method
- Signature: (self, bookId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bookId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.preSelectedFreeXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData"
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.setBook

- Kind: method
- Signature: (self, book, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "book", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.setFreeXpFromPreSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.setPreSelectedBook

- Kind: method
- Signature: (self, book)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "book"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.setPreSelectedFreeXp

- Kind: method
- Signature: (self, freeXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "freeXp"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 113, 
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

- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.clear (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.clearPreSelected (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.getAcquiringBooksXpValues (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.getAllAquiringBooksXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.getBookCountById (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.getPersonalBookId (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.isBookPreSelecteed (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.setBook (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.setFreeXpFromPreSelected (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.setPreSelectedBook (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.setPreSelectedFreeXp (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.books (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.freeXp (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.hasAnyBook (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.hasCommonBook (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.hasPersonalBook (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData.preSelectedFreeXp (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data.QuickTrainingSelectionData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.quick_training_selection_data — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:49Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 19 relationships.
