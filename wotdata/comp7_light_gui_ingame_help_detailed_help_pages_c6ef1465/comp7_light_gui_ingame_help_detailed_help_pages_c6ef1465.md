# comp7_light.gui.ingame_help.detailed_help_pages runtime API

- Module: comp7_light.gui.ingame_help.detailed_help_pages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:39Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### comp7_light.gui.ingame_help.detailed_help_pages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "Comp7CorePagesBuilder", 
    "Comp7LightPagesBuilder", 
    "HelpPagePriority", 
    "R", 
    "absolute_import"
  ]
}

### comp7_light.gui.ingame_help.detailed_help_pages.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_CORE_RES_ROOT_IMAGES", 
    "_CORE_RES_ROOT_TEXTS", 
    "_MODE_RES_ROOT_IMAGES", 
    "_MODE_RES_ROOT_TEXTS", 
    "_PAGE_NAMES", 
    "_getDescr", 
    "_getHeader", 
    "_getImage", 
    "_getPageResBranchImages", 
    "_getPageResBranchTexts", 
    "_getTitle", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

### comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getDescr

- Kind: method
- Signature: (cls, pageName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

### comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getHeader

- Kind: method
- Signature: (cls, pageName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

### comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getImage

- Kind: method
- Signature: (cls, pageName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

### comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getPageResBranchImages

- Kind: method
- Signature: (cls, pageName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

### comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getPageResBranchTexts

- Kind: method
- Signature: (cls, pageName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

### comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getTitle

- Kind: method
- Signature: (cls, pageName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

### comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder.buildPages

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

### comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
}

### comp7_light.gui.ingame_help.detailed_help_pages.Comp7LightPagesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_MODE_RES_ROOT_IMAGES", 
    "_MODE_RES_ROOT_TEXTS", 
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "priority"
  ], 
  "bases": [
    "comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder"
  ]
}

### comp7_light.gui.ingame_help.detailed_help_pages.Comp7LightPagesBuilder._collectHelpCtx

- Kind: method
- Signature: (cls, ctx, arenaVisitor, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.ingame_help.detailed_help_pages.Comp7LightPagesBuilder"
}

### comp7_light.gui.ingame_help.detailed_help_pages.Comp7LightPagesBuilder.priority

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.ingame_help.detailed_help_pages.Comp7LightPagesBuilder"
}

### comp7_light.gui.ingame_help.detailed_help_pages.HelpPagePriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COMP7_LIGHT"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.HelpPagePriority"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.ingame_help.detailed_help_pages.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- comp7_light.gui.ingame_help.detailed_help_pages.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder — DECLARES_METHOD → comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getDescr (Runtime class dictionary)
- comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder — DECLARES_METHOD → comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getHeader (Runtime class dictionary)
- comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder — DECLARES_METHOD → comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getImage (Runtime class dictionary)
- comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder — DECLARES_METHOD → comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getPageResBranchImages (Runtime class dictionary)
- comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder — DECLARES_METHOD → comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getPageResBranchTexts (Runtime class dictionary)
- comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder — DECLARES_METHOD → comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder._getTitle (Runtime class dictionary)
- comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder — DECLARES_METHOD → comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder.buildPages (Runtime class dictionary)
- comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder — DECLARES_METHOD → comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder.priority (Runtime class dictionary)
- comp7_light.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder — INHERITS → gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- comp7_light.gui.ingame_help.detailed_help_pages.Comp7LightPagesBuilder — DECLARES_METHOD → comp7_light.gui.ingame_help.detailed_help_pages.Comp7LightPagesBuilder._collectHelpCtx (Runtime class dictionary)
- comp7_light.gui.ingame_help.detailed_help_pages.Comp7LightPagesBuilder — DECLARES_METHOD → comp7_light.gui.ingame_help.detailed_help_pages.Comp7LightPagesBuilder.priority (Runtime class dictionary)
- comp7_light.gui.ingame_help.detailed_help_pages.Comp7LightPagesBuilder — INHERITS → comp7_core.gui.ingame_help.detailed_help_pages.Comp7CorePagesBuilder (Runtime class __bases__)
- comp7_light.gui.ingame_help.detailed_help_pages.HelpPagePriority — INHERITS → gui.ingame_help.detailed_help_pages.HelpPagePriority (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:48Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 15 relationships.
