# gui.game_loading.resources.cdn.history runtime API

- Module: gui.game_loading.resources.cdn.history
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:17Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.game_loading.resources.cdn.history

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ViewHistory", 
    "_g_viewHistory", 
    "_logger", 
    "createSequenceModel", 
    "deleteFile", 
    "dumpSequenceModel", 
    "generateKey", 
    "getOrCreateViewHistory", 
    "loadDictFromJsonFile", 
    "loggers", 
    "os", 
    "saveDictToJsonFile", 
    "saveViewHistory", 
    "typing"
  ]
}

### gui.game_loading.resources.cdn.history.ViewHistory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_changed", 
    "_filePath", 
    "_history", 
    "_rawSelectedSequence", 
    "_selectedSequence", 
    "addSequenceSlideViewsCount", 
    "delete", 
    "deleteSelectedSequence", 
    "getSequenceSlideViewsCount", 
    "getSequenceViewsCount", 
    "load", 
    "removeSequenceFromHistory", 
    "save", 
    "selectSequence", 
    "selectedSequence"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.resources.cdn.history.ViewHistory._rawSelectedSequence

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

### gui.game_loading.resources.cdn.history.ViewHistory.addSequenceSlideViewsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

### gui.game_loading.resources.cdn.history.ViewHistory.delete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

### gui.game_loading.resources.cdn.history.ViewHistory.deleteSelectedSequence

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

### gui.game_loading.resources.cdn.history.ViewHistory.getSequenceSlideViewsCount

- Kind: method
- Signature: (self, sequence, slide)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

### gui.game_loading.resources.cdn.history.ViewHistory.getSequenceViewsCount

- Kind: method
- Signature: (self, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

### gui.game_loading.resources.cdn.history.ViewHistory.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

### gui.game_loading.resources.cdn.history.ViewHistory.removeSequenceFromHistory

- Kind: method
- Signature: (self, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

### gui.game_loading.resources.cdn.history.ViewHistory.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

### gui.game_loading.resources.cdn.history.ViewHistory.selectSequence

- Kind: method
- Signature: (self, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

### gui.game_loading.resources.cdn.history.ViewHistory.selectedSequence

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.history.ViewHistory"
}

### gui.game_loading.resources.cdn.history._logger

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

### gui.game_loading.resources.cdn.history.createSequenceModel

- Kind: function
- Signature: (rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_loading.resources.cdn.history.deleteFile

- Kind: function
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_loading.resources.cdn.history.dumpSequenceModel

- Kind: function
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_loading.resources.cdn.history.generateKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_loading.resources.cdn.history.getOrCreateViewHistory

- Kind: function
- Signature: (dirPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_loading.resources.cdn.history.loadDictFromJsonFile

- Kind: function
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_loading.resources.cdn.history.saveDictToJsonFile

- Kind: function
- Signature: (filePath, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_loading.resources.cdn.history.saveViewHistory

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

- gui.game_loading.resources.cdn.history.ViewHistory — DECLARES_METHOD → gui.game_loading.resources.cdn.history.ViewHistory.addSequenceSlideViewsCount (Runtime class dictionary)
- gui.game_loading.resources.cdn.history.ViewHistory — DECLARES_METHOD → gui.game_loading.resources.cdn.history.ViewHistory.delete (Runtime class dictionary)
- gui.game_loading.resources.cdn.history.ViewHistory — DECLARES_METHOD → gui.game_loading.resources.cdn.history.ViewHistory.deleteSelectedSequence (Runtime class dictionary)
- gui.game_loading.resources.cdn.history.ViewHistory — DECLARES_METHOD → gui.game_loading.resources.cdn.history.ViewHistory.getSequenceSlideViewsCount (Runtime class dictionary)
- gui.game_loading.resources.cdn.history.ViewHistory — DECLARES_METHOD → gui.game_loading.resources.cdn.history.ViewHistory.getSequenceViewsCount (Runtime class dictionary)
- gui.game_loading.resources.cdn.history.ViewHistory — DECLARES_METHOD → gui.game_loading.resources.cdn.history.ViewHistory.load (Runtime class dictionary)
- gui.game_loading.resources.cdn.history.ViewHistory — DECLARES_METHOD → gui.game_loading.resources.cdn.history.ViewHistory.removeSequenceFromHistory (Runtime class dictionary)
- gui.game_loading.resources.cdn.history.ViewHistory — DECLARES_METHOD → gui.game_loading.resources.cdn.history.ViewHistory.save (Runtime class dictionary)
- gui.game_loading.resources.cdn.history.ViewHistory — DECLARES_METHOD → gui.game_loading.resources.cdn.history.ViewHistory.selectSequence (Runtime class dictionary)
- gui.game_loading.resources.cdn.history.ViewHistory — DECLARES_PROPERTY → gui.game_loading.resources.cdn.history.ViewHistory._rawSelectedSequence (Runtime property descriptor)
- gui.game_loading.resources.cdn.history.ViewHistory — DECLARES_PROPERTY → gui.game_loading.resources.cdn.history.ViewHistory.selectedSequence (Runtime property descriptor)
- gui.game_loading.resources.cdn.history.ViewHistory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.history — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.resources.cdn.history — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.resources.cdn.history — IMPORTS → os (Runtime module namespace reference)
- gui.game_loading.resources.cdn.history — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:46:05Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 16 relationships.
