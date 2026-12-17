# gui.impl.auxiliary.tooltips.simple_tooltip runtime API

- Module: gui.impl.auxiliary.tooltips.simple_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:55Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.impl.auxiliary.tooltips.simple_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DecoratedTooltipWindow", 
    "HeaderType", 
    "R", 
    "SimpleIconTooltipView", 
    "SimpleTooltipContent", 
    "absolute_import", 
    "createSimpleIconTooltip", 
    "createSimpleTooltip", 
    "typing"
  ]
}

### gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_onReady", 
    "_posX", 
    "_posY", 
    "move"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.simple_tooltip.HeaderType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALERT", 
    "ATTENTION", 
    "BLOCKER", 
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

### gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SimpleIconTooltipView__body", 
    "_SimpleIconTooltipView__header", 
    "_SimpleIconTooltipView__headerType", 
    "_SimpleIconTooltipView__icon", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/tooltips/simple_icon_tooltip_view.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView"
}

### gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent._onLoading

- Kind: method
- Signature: (self, header, body, note, alert)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "header", 
      "body", 
      "note", 
      "alert"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/tooltip_window.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent"
}

### gui.impl.auxiliary.tooltips.simple_tooltip.createSimpleIconTooltip

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tooltips/simple_tooltip.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tooltips.simple_tooltip.createSimpleTooltip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "parent", 
      "event", 
      "header", 
      "body"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/tooltips/simple_tooltip.py", 
    "first_line": 15, 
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

- gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow — DECLARES_METHOD → gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow._onReady (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow — DECLARES_METHOD → gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow.move (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.auxiliary.tooltips.simple_tooltip.HeaderType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView — DECLARES_METHOD → gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView._onLoading (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView — DECLARES_PROPERTY → gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView.viewModel (Runtime property descriptor)
- gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent — DECLARES_METHOD → gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent — DECLARES_PROPERTY → gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.auxiliary.tooltips.simple_tooltip — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:55Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 11 relationships.
