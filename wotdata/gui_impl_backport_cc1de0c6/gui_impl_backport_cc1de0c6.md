# gui.impl.backport runtime API

- Module: gui.impl.backport
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:29Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.impl.backport

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "BackportContextMenuWindow", 
    "BackportTooltipWindow", 
    "TooltipData", 
    "absolute_import", 
    "backport_context_menu", 
    "backport_pop_over", 
    "backport_r", 
    "backport_system_locale", 
    "backport_time_utils", 
    "backport_tooltip", 
    "createContextMenuData", 
    "createTooltipData", 
    "getDateTimeFormat", 
    "getFractionalFormat", 
    "getGoldFormat", 
    "getIntegralFormat", 
    "getLongDateFormat", 
    "getLongTimeFormat", 
    "getNiceNumberFormat", 
    "getShortDateFormat", 
    "getShortDateTimeFormat", 
    "getShortTimeFormat", 
    "getTillTimeStringByRClass", 
    "getYearMonthFormat", 
    "image", 
    "layout", 
    "lower", 
    "msgid", 
    "ntext", 
    "sound", 
    "text", 
    "upper"
  ]
}

### gui.impl.backport.BackportContextMenuWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.backport.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.BackportContextMenuWindow"
}

### gui.impl.backport.BackportContextMenuWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.BackportContextMenuWindow"
}

### gui.impl.backport.BackportContextMenuWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.BackportContextMenuWindow"
}

### gui.impl.backport.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.backport.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.backport.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.TooltipData"
}

### gui.impl.backport.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.backport.TooltipData"
}

### gui.impl.backport.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.backport.TooltipData"
}

### gui.impl.backport.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.TooltipData"
}

### gui.impl.backport.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.TooltipData"
}

### gui.impl.backport.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.TooltipData"
}

### gui.impl.backport.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.TooltipData"
}

### gui.impl.backport.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.TooltipData"
}

### gui.impl.backport.createContextMenuData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.getDateTimeFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.getFractionalFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.getGoldFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.getIntegralFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.getLongDateFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.getLongTimeFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.getNiceNumberFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.getShortDateFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.getShortDateTimeFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.getShortTimeFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.getTillTimeStringByRClass

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.getYearMonthFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.image

- Kind: function
- Signature: (resId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.layout

- Kind: function
- Signature: (resId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.lower

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.msgid

- Kind: function
- Signature: (resId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.ntext

- Kind: function
- Signature: (resId, n, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.sound

- Kind: function
- Signature: (resId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.text

- Kind: function
- Signature: (resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.upper

- Kind: function
- Signature: (value)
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

- gui.impl.backport.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.backport.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- gui.impl.backport.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.backport.BackportContextMenuWindow._finalize (Runtime class dictionary)
- gui.impl.backport.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.backport.BackportContextMenuWindow._initialize (Runtime class dictionary)
- gui.impl.backport.BackportContextMenuWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.backport.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.backport.TooltipData — DECLARES_METHOD → gui.impl.backport.TooltipData._asdict (Runtime class dictionary)
- gui.impl.backport.TooltipData — DECLARES_METHOD → gui.impl.backport.TooltipData._make (Runtime class dictionary)
- gui.impl.backport.TooltipData — DECLARES_METHOD → gui.impl.backport.TooltipData._replace (Runtime class dictionary)
- gui.impl.backport.TooltipData — DECLARES_PROPERTY → gui.impl.backport.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.backport.TooltipData — DECLARES_PROPERTY → gui.impl.backport.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.backport.TooltipData — DECLARES_PROPERTY → gui.impl.backport.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.backport.TooltipData — DECLARES_PROPERTY → gui.impl.backport.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.backport.TooltipData — DECLARES_PROPERTY → gui.impl.backport.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.backport.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.backport — IMPORTS → gui.impl.backport.backport_context_menu (Runtime module namespace reference)
- gui.impl.backport — IMPORTS → gui.impl.backport.backport_pop_over (Runtime module namespace reference)
- gui.impl.backport — IMPORTS → gui.impl.backport.backport_r (Runtime module namespace reference)
- gui.impl.backport — IMPORTS → gui.impl.backport.backport_system_locale (Runtime module namespace reference)
- gui.impl.backport — IMPORTS → gui.impl.backport.backport_time_utils (Runtime module namespace reference)
- gui.impl.backport — IMPORTS → gui.impl.backport.backport_tooltip (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:29Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 20 relationships.
