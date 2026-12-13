# gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog runtime API

- Module: gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:03Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ConfirmExchangeDialog", 
    "ConfirmExchangeDialogMeta", 
    "EVENT_BUS_SCOPE", 
    "SystemMessages", 
    "absolute_import", 
    "adisp_process", 
    "events", 
    "g_eventBus", 
    "handleAndRoundStepperInput", 
    "handleUserValuesInput", 
    "showAllPersonalDiscountsWindow"
  ]
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ConfirmExchangeDialog__prepareAndSendData", 
    "_ConfirmExchangeDialog__removeMeta", 
    "_ConfirmExchangeDialog__setMeta", 
    "_callHandler", 
    "_dispose", 
    "_populate", 
    "exchange", 
    "onSelectedAmountChanged", 
    "onWindowClose", 
    "openDiscountInfoPage", 
    "updateDialog"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog._ConfirmExchangeDialog__prepareAndSendData

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog"
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog._ConfirmExchangeDialog__removeMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog"
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog._ConfirmExchangeDialog__setMeta

- Kind: method
- Signature: (self, meta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog"
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog._callHandler

- Kind: method
- Signature: (self, success, *kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog"
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog"
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog"
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog.exchange

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog"
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog.onSelectedAmountChanged

- Kind: method
- Signature: (self, goldValue, needItemsValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog"
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog"
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog.openDiscountInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog"
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog.updateDialog

- Kind: method
- Signature: (self, meta, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog"
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setExchangeValuesS", 
    "as_updateS", 
    "exchange", 
    "onSelectedAmountChanged", 
    "openDiscountInfoPage"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta.as_setExchangeValuesS

- Kind: method
- Signature: (self, goldValue, needItemsValue, discountsAmountApplied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta.as_updateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta.exchange

- Kind: method
- Signature: (self, goldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta.onSelectedAmountChanged

- Kind: method
- Signature: (self, goldValue, needItemsValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta.openDiscountInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.handleAndRoundStepperInput

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.handleUserValuesInput

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.showAllPersonalDiscountsWindow

- Kind: function
- Signature: (exchangeRateType, selectedValue)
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

- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta.as_setExchangeValuesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta.as_updateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta.onSelectedAmountChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta.openDiscountInfoPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialogMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog._ConfirmExchangeDialog__prepareAndSendData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog._ConfirmExchangeDialog__removeMeta (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog._ConfirmExchangeDialog__setMeta (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog._callHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog.onSelectedAmountChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog.openDiscountInfoPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog.updateDialog (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.ConfirmExchangeDialog — INHERITS → gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.exchange.ConfirmExchangeDialog — IMPORTS → gui.shared.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:03Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 21 relationships.
