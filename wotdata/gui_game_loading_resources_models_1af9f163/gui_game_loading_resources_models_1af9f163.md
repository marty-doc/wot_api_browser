# gui.game_loading.resources.models runtime API

- Module: gui.game_loading.resources.models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:17Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.game_loading.resources.models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseResourceModel", 
    "InfoStyles", 
    "LocalImageModel", 
    "LogoModel", 
    "Optional", 
    "StatusTextModel", 
    "TYPE_CHECKING", 
    "Union"
  ]
}

### gui.game_loading.resources.models.BaseResourceModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "minShowTimeSec"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.resources.models.InfoStyles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CHINA", 
    "DEFAULT", 
    "KOREA", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

### gui.game_loading.resources.models.LocalImageModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "descriptionText", 
    "imageAbsolutePath", 
    "imageRelativePath", 
    "localizationText", 
    "transition", 
    "vfx"
  ], 
  "bases": [
    "gui.game_loading.resources.models.BaseResourceModel"
  ]
}

### gui.game_loading.resources.models.LogoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "info", 
    "infoStyle", 
    "showCopyright", 
    "showVersion", 
    "transition", 
    "type"
  ], 
  "bases": [
    "gui.game_loading.resources.models.BaseResourceModel"
  ]
}

### gui.game_loading.resources.models.StatusTextModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "text"
  ], 
  "bases": [
    "gui.game_loading.resources.models.BaseResourceModel"
  ]
}

### gui.game_loading.resources.models.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_loading.resources.models.BaseResourceModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.models.InfoStyles — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.resources.models.InfoStyles — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.resources.models.LocalImageModel — INHERITS → gui.game_loading.resources.models.BaseResourceModel (Runtime class __bases__)
- gui.game_loading.resources.models.LogoModel — INHERITS → gui.game_loading.resources.models.BaseResourceModel (Runtime class __bases__)
- gui.game_loading.resources.models.StatusTextModel — INHERITS → gui.game_loading.resources.models.BaseResourceModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:46:13Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
