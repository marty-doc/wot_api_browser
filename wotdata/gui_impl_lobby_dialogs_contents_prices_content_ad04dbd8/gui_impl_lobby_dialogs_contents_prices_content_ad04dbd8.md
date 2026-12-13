# gui.impl.lobby.dialogs.contents.prices_content runtime API

- Module: gui.impl.lobby.dialogs.contents.prices_content
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:57:54Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.contents.prices_content

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DialogContent", 
    "DialogPricesContent", 
    "DialogPricesContentModel", 
    "DialogPricesTooltip", 
    "R", 
    "ViewSettings"
  ]
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_DialogPricesContent__iconAdditionalCost", 
    "_DialogPricesContent__iconMainCost", 
    "_DialogPricesContent__labelAdditionalCost", 
    "_DialogPricesContent__labelMainCost", 
    "_DialogPricesContent__labelTotalCost", 
    "_DialogPricesContent__totalCost", 
    "_DialogPricesContent__valueAdditionalCost", 
    "_DialogPricesContent__valueMainCost", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "createToolTipContent", 
    "setData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogContent"
  ]
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent"
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent.setData

- Kind: method
- Signature: (self, valueMainCost, iconMainCost, labelMainCost, valueAdditionalCost, iconAdditionalCost, labelAdditionalCost, totalCost, labelTotalCost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent"
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent"
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getHasAdditionalCost", 
    "getTooltipId", 
    "getValueAdditionalType", 
    "getValueMainType", 
    "setHasAdditionalCost", 
    "setTooltipId", 
    "valueAdditional", 
    "valueMain"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.getHasAdditionalCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.getValueAdditionalType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.getValueMainType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.setHasAdditionalCost

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.valueAdditional

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.valueMain

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel"
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip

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
    "setData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip.setData

- Kind: method
- Signature: (self, valueMainCost, iconMainCost, labelMainCost, valueAdditionalCost, iconAdditionalCost, labelAdditionalCost, totalCost, labelTotalCost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip"
}

### gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip"
}

### gui.impl.lobby.dialogs.contents.prices_content.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.contents.prices_content.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.dialogs.contents.prices_content.DialogContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.getHasAdditionalCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.getTooltipId (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.getValueAdditionalType (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.getValueMainType (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.setHasAdditionalCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.setTooltipId (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.valueAdditional (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel.valueMain (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContentModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent.setData (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesContent — INHERITS → gui.impl.pub.dialog_window.DialogContent (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip.setData (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.DialogPricesTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.prices_content.ViewSettings — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.prices_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.prices_content.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.prices_content.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:57:54Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.
