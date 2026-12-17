# gui.impl.dialogs.sub_views.footer.single_price_footer runtime API

- Module: gui.impl.dialogs.sub_views.footer.single_price_footer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:21Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.impl.dialogs.sub_views.footer.single_price_footer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "R", 
    "SinglePrice", 
    "SinglePriceFooter", 
    "absolute_import"
  ]
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "LAYOUT_DYN_ACCESSOR", 
    "_SinglePrice__currencyTypeClass", 
    "_SinglePrice__price", 
    "_SinglePrice__showDiscountValue", 
    "_SinglePrice__size", 
    "_SinglePrice__text", 
    "_SinglePrice__updateViewModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_itemsCache", 
    "_moneyChangeHandler", 
    "_onLoading", 
    "createToolTipContent", 
    "setSize", 
    "setText", 
    "updatePrice", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice._SinglePrice__updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/common/single_price.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/common/single_price.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice._moneyChangeHandler

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/common/single_price.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/common/single_price.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/common/single_price.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.setSize

- Kind: method
- Signature: (self, newSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newSize"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/common/single_price.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.setText

- Kind: method
- Signature: (self, newText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newText"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/common/single_price.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.updatePrice

- Kind: method
- Signature: (self, newPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/common/single_price.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice"
}

### gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePriceFooter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LAYOUT_DYN_ACCESSOR", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.common.single_price.SinglePrice"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePriceFooter — INHERITS → gui.impl.dialogs.sub_views.common.single_price.SinglePrice (Runtime class __bases__)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice — DECLARES_METHOD → gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice._SinglePrice__updateViewModel (Runtime class dictionary)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice — DECLARES_METHOD → gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice._finalize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice — DECLARES_METHOD → gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice._moneyChangeHandler (Runtime class dictionary)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice — DECLARES_METHOD → gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice — DECLARES_METHOD → gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice — DECLARES_METHOD → gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.setSize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice — DECLARES_METHOD → gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.setText (Runtime class dictionary)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice — DECLARES_METHOD → gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.updatePrice (Runtime class dictionary)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice.viewModel (Runtime property descriptor)
- gui.impl.dialogs.sub_views.footer.single_price_footer.SinglePrice — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:21Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
