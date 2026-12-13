# holiday_ops.gui.impl.lobby.lootbox_system.decorators runtime API

- Module: holiday_ops.gui.impl.lobby.lootbox_system.decorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:05Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.lootbox_system.decorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 13, 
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
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.decorators.DecorationTooltip"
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
  "attribute_count": 11, 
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
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.decorators.RandomResourceTooltip"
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
  "attribute_count": 11, 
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
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.decorators.ResourceTooltip"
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
  "callable": true
}

### holiday_ops.gui.impl.lobby.lootbox_system.decorators.createTooltipContentDecorator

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

- 2026-12-13T12:32:05Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 9 relationships.
