# Static script analysis

- Source: scripts/client/gui/platform/products_fetcher/wot_shop/descriptors/product_descriptor.py
- Source type: loose
- Package: 
- SHA-1: dbc33dfdf49eea178ae7a6cc4a89f876d2687163
- Status: **SOURCE_PARSED**
- Module: product_descriptor

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ProductDescriptor — class (line 4)
  - Bases: BaseDescriptor
- ProductDescriptor.productID — property (line 6)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ProductDescriptor.productCode — property (line 10)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ProductDescriptor.categories — property (line 14)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ProductDescriptor.category — property (line 18)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ProductDescriptor.purchasable — property (line 22)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ProductDescriptor.price — property (line 26)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ProductDescriptor.currencyName — property (line 30)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ProductDescriptor.originalPrice — property (line 34)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ProductDescriptor.promotion — property (line 38)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ProductDescriptor.discountPrice — property (line 42)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ProductDescriptor.entitlements — property (line 48)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ProductDescriptor.description — property (line 52)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())

## Imports and inheritance

- product_descriptor -> gui.platform.products_fetcher.product_descriptor (IMPORTS, line 2)
- product_descriptor.ProductDescriptor -> BaseDescriptor (INHERITS, line 4)

## Function and method calls

- ProductDescriptor.productID -> self._getFromParams (line 8)
- ProductDescriptor.productCode -> self._getFromParams (line 12)
- ProductDescriptor.categories -> self._getFromParams (line 16)
- ProductDescriptor.purchasable -> self._getFromParams (line 24)
- ProductDescriptor.price -> self._getFromParams (line 28)
- ProductDescriptor.currencyName -> self.price.get (line 32)
- ProductDescriptor.originalPrice -> self.price.get (line 36)
- ProductDescriptor.promotion -> self._getFromParams (line 40)
- ProductDescriptor.discountPrice -> self.promotion.get (line 45)
- ProductDescriptor.entitlements -> self._getFromParams (line 50)
- ProductDescriptor.description -> self._getFromParams (line 54)

## Attribute access

- self._getFromParams [LOAD] (line 8)
- self._getFromParams [LOAD] (line 12)
- self._getFromParams [LOAD] (line 16)
- self.categories [LOAD] (line 20)
- self._getFromParams [LOAD] (line 24)
- self._getFromParams [LOAD] (line 28)
- self.price.get [LOAD] (line 32)
- self.price [LOAD] (line 32)
- self.price.get [LOAD] (line 36)
- self.price [LOAD] (line 36)
- self._getFromParams [LOAD] (line 40)
- self.promotion [LOAD] (line 44)
- self.promotion.get [LOAD] (line 45)
- self.promotion [LOAD] (line 45)
- self._getFromParams [LOAD] (line 50)
- self._getFromParams [LOAD] (line 54)

## Control flow and exception handling

- RETURN in ProductDescriptor.productID (line 8)
- RETURN in ProductDescriptor.productCode (line 12)
- RETURN in ProductDescriptor.categories (line 16)
- RETURN in ProductDescriptor.category (line 20)
- RETURN in ProductDescriptor.purchasable (line 24)
- RETURN in ProductDescriptor.price (line 28)
- RETURN in ProductDescriptor.currencyName (line 32)
- RETURN in ProductDescriptor.originalPrice (line 36)
- RETURN in ProductDescriptor.promotion (line 40)
- IF in ProductDescriptor.discountPrice (line 44)
- RETURN in ProductDescriptor.discountPrice (line 45)
- RETURN in ProductDescriptor.discountPrice (line 46)
- RETURN in ProductDescriptor.entitlements (line 50)
- RETURN in ProductDescriptor.description (line 54)

## Name references

- self in ProductDescriptor.productID (line 8)
- self in ProductDescriptor.productCode (line 12)
- self in ProductDescriptor.categories (line 16)
- self in ProductDescriptor.category (line 20)
- self in ProductDescriptor.purchasable (line 24)
- False in ProductDescriptor.purchasable (line 24)
- self in ProductDescriptor.price (line 28)
- self in ProductDescriptor.currencyName (line 32)
- self in ProductDescriptor.originalPrice (line 36)
- self in ProductDescriptor.promotion (line 40)
- self in ProductDescriptor.discountPrice (line 44)
- self in ProductDescriptor.discountPrice (line 45)
- self in ProductDescriptor.entitlements (line 50)
- self in ProductDescriptor.description (line 54)
