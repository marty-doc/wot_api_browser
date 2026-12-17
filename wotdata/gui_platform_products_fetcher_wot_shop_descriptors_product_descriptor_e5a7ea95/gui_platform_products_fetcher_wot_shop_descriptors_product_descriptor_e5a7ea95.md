# gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor runtime API

- Module: gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:31Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseDescriptor", 
    "ProductDescriptor"
  ]
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "STOREFRONT_NAMESPACE", 
    "_getFromMetadata", 
    "_getFromParams", 
    "_getImageURL", 
    "claimURL", 
    "description", 
    "destroy", 
    "extendData", 
    "isDescriptorFull", 
    "largeImageURL", 
    "mediumImageURL", 
    "metadata", 
    "name", 
    "productCode", 
    "productID", 
    "productUrl", 
    "shortDescription", 
    "smallImageURL"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor._getFromMetadata

- Kind: method
- Signature: (self, valueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valueName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/product_descriptor.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor._getFromParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/platform/products_fetcher/product_descriptor.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor._getImageURL

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/product_descriptor.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.claimURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/product_descriptor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.extendData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/product_descriptor.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.isDescriptorFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.largeImageURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.mediumImageURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.productCode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.productID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.productUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.smallImageURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "categories", 
    "category", 
    "currencyName", 
    "description", 
    "discountPrice", 
    "entitlements", 
    "originalPrice", 
    "price", 
    "productCode", 
    "productID", 
    "promotion", 
    "purchasable"
  ], 
  "bases": [
    "gui.platform.products_fetcher.product_descriptor.ProductDescriptor"
  ]
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.categories

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.currencyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.discountPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.entitlements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.originalPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.productCode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.productID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.promotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.purchasable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor._getFromMetadata (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor._getFromParams (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor._getImageURL (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.destroy (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.extendData (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.claimURL (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.description (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.isDescriptorFull (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.largeImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.mediumImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.metadata (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.name (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.productCode (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.productID (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.productUrl (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.shortDescription (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor.smallImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.BaseDescriptor — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.categories (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.category (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.currencyName (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.description (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.discountPrice (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.entitlements (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.originalPrice (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.price (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.productCode (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.productID (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.promotion (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor.purchasable (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.product_descriptor.ProductDescriptor — INHERITS → gui.platform.products_fetcher.product_descriptor.ProductDescriptor (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:31Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 31 relationships.
