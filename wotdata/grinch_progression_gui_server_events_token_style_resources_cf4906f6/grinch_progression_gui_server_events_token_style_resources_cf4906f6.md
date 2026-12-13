# grinch_progression.gui.server_events.token_style_resources runtime API

- Module: grinch_progression.gui.server_events.token_style_resources
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:26Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### grinch_progression.gui.server_events.token_style_resources

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "GRINCH_TOKEN_STYLES", 
    "GrinchTokenStyleResources", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "getGrinchTokenDescription", 
    "getGrinchTokenImage", 
    "getGrinchTokenName", 
    "logging", 
    "registerGrinchTokenStyleResources", 
    "typing"
  ]
}

### grinch_progression.gui.server_events.token_style_resources.GRINCH_TOKEN_STYLES

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.tuple"
}

### grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_styleID", 
    "getDescription", 
    "getImage", 
    "getTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources"
}

### grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources.getImage

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources"
}

### grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources"
}

### grinch_progression.gui.server_events.token_style_resources._logger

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

### grinch_progression.gui.server_events.token_style_resources.getGrinchTokenDescription

- Kind: function
- Signature: (iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression.gui.server_events.token_style_resources.getGrinchTokenImage

- Kind: function
- Signature: (size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression.gui.server_events.token_style_resources.getGrinchTokenName

- Kind: function
- Signature: (iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression.gui.server_events.token_style_resources.registerGrinchTokenStyleResources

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

- grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources — DECLARES_METHOD → grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources.getDescription (Runtime class dictionary)
- grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources — DECLARES_METHOD → grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources.getImage (Runtime class dictionary)
- grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources — DECLARES_METHOD → grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources.getTitle (Runtime class dictionary)
- grinch_progression.gui.server_events.token_style_resources.GrinchTokenStyleResources — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.server_events.token_style_resources — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch_progression.gui.server_events.token_style_resources — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- grinch_progression.gui.server_events.token_style_resources — IMPORTS → logging (Runtime module namespace reference)
- grinch_progression.gui.server_events.token_style_resources — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:26Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 8 relationships.
