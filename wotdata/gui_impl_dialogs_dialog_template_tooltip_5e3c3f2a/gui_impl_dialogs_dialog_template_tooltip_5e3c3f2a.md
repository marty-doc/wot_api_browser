# gui.impl.dialogs.dialog_template_tooltip runtime API

- Module: gui.impl.dialogs.dialog_template_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:14Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.impl.dialogs.dialog_template_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DialogTemplateTooltip", 
    "TooltipType", 
    "absolute_import", 
    "typing"
  ]
}

### gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DialogTemplateTooltip__isBackportTooltip", 
    "_DialogTemplateTooltip__tooltipFactory", 
    "_DialogTemplateTooltip__updateTooltipType", 
    "_DialogTemplateTooltip__viewModel", 
    "dispose", 
    "initialize", 
    "isBackportTooltip", 
    "tooltipFactory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip._DialogTemplateTooltip__updateTooltipType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_tooltip.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_tooltip.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip.initialize

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_tooltip.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip.isBackportTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip"
}

### gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip.tooltipFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip"
}

### gui.impl.dialogs.dialog_template_tooltip.TooltipType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ABSENT", 
    "BACKPORT", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip — DECLARES_METHOD → gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip._DialogTemplateTooltip__updateTooltipType (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip — DECLARES_METHOD → gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip.dispose (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip — DECLARES_METHOD → gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip.initialize (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip.isBackportTooltip (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip.tooltipFactory (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_tooltip.TooltipType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_tooltip — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:14Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 8 relationships.
