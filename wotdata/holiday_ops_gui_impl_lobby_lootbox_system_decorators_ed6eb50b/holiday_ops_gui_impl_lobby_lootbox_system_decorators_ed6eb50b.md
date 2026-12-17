# holiday_ops.gui.impl.lobby.lootbox_system.decorators runtime API

- Module: holiday_ops.gui.impl.lobby.lootbox_system.decorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:10Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.lootbox_system.decorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DecorationTooltip", 
    "R", 
    "RandomResourceTooltip", 
    "ResourceTooltip", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "createHOTooltipContentDecorator", 
    "createTooltipContentDecorator"
  ]
}

### holiday_ops.gui.impl.lobby.lootbox_system.decorators.DecorationTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DecorationTooltip__hoController", 
    "_DecorationTooltip__itemsCache", 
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

### holiday_ops.gui.impl.lobby.lootbox_system.decorators.DecorationTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.decorators.DecorationTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/decoration_tooltip.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.decorators.DecorationTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.decorators.DecorationTooltip"
}

### holiday_ops.gui.impl.lobby.lootbox_system.decorators.RandomResourceTooltip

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
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.lootbox_system.decorators.RandomResourceTooltip._onLoading

- Kind: method
- Signature: (self, resourceValue, isShownFromStore)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.decorators.RandomResourceTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "resourceValue", 
      "isShownFromStore"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/random_resource_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.decorators.RandomResourceTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.decorators.RandomResourceTooltip"
}

### holiday_ops.gui.impl.lobby.lootbox_system.decorators.ResourceTooltip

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
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.lootbox_system.decorators.ResourceTooltip._onLoading

- Kind: method
- Signature: (self, resourceType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.decorators.ResourceTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/resource_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.decorators.ResourceTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.decorators.ResourceTooltip"
}

### holiday_ops.gui.impl.lobby.lootbox_system.decorators.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### holiday_ops.gui.impl.lobby.lootbox_system.decorators.createHOTooltipContentDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/decorators.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.decorators.createTooltipContentDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/decorators.py", 
    "first_line": 65, 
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

- holiday_ops.gui.impl.lobby.lootbox_system.decorators.DecorationTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.decorators.DecorationTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.decorators.DecorationTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.lootbox_system.decorators.DecorationTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.lootbox_system.decorators.DecorationTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.decorators.RandomResourceTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.decorators.RandomResourceTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.decorators.RandomResourceTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.lootbox_system.decorators.RandomResourceTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.lootbox_system.decorators.RandomResourceTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.decorators.ResourceTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.decorators.ResourceTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.decorators.ResourceTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.lootbox_system.decorators.ResourceTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.lootbox_system.decorators.ResourceTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:10Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 9 relationships.
