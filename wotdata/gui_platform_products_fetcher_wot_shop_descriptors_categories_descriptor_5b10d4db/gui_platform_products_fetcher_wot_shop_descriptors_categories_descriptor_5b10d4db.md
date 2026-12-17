# gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor runtime API

- Module: gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:31Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CategoriesDescriptor", 
    "ProductDescriptor"
  ]
}

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.CategoriesDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "code", 
    "metadata"
  ], 
  "bases": [
    "gui.platform.products_fetcher.product_descriptor.ProductDescriptor"
  ]
}

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.CategoriesDescriptor.code

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.CategoriesDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.CategoriesDescriptor.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.CategoriesDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor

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

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor._getFromMetadata

- Kind: method
- Signature: (self, valueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor", 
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

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor._getFromParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor", 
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

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor._getImageURL

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor", 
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

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.claimURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor", 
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

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.extendData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor", 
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

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.isDescriptorFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.largeImageURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.mediumImageURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.productCode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.productID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.productUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.smallImageURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.CategoriesDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.CategoriesDescriptor.code (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.CategoriesDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.CategoriesDescriptor.metadata (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.CategoriesDescriptor — INHERITS → gui.platform.products_fetcher.product_descriptor.ProductDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor._getFromMetadata (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor._getFromParams (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor._getImageURL (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.destroy (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.extendData (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.claimURL (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.description (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.isDescriptorFull (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.largeImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.mediumImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.metadata (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.name (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.productCode (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.productID (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.productUrl (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.shortDescription (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor.smallImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.descriptors.categories_descriptor.ProductDescriptor — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:31Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.
