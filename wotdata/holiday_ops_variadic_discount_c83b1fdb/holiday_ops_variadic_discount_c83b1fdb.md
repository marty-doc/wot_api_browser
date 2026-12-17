# holiday_ops.variadic_discount runtime API

- Module: holiday_ops.variadic_discount
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:49Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### holiday_ops.variadic_discount

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DiscountBonusModel", 
    "IItemsCache", 
    "VARIADIC_DISCOUNT_NAME", 
    "VariadicDiscount", 
    "_logger", 
    "absolute_import", 
    "createDiscountBonusModel", 
    "dependency", 
    "holiday_ops", 
    "logging", 
    "range", 
    "typing", 
    "updateSelectedVehicleForBonus", 
    "viewvalues"
  ]
}

### holiday_ops.variadic_discount.DiscountBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getDiscount", 
    "getLevel", 
    "getSelectedVehicle", 
    "getVariadicID", 
    "setDiscount", 
    "setLevel", 
    "setSelectedVehicle", 
    "setVariadicID"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

### holiday_ops.variadic_discount.DiscountBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/bonuses/discount_bonus_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.DiscountBonusModel.getDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/bonuses/discount_bonus_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.DiscountBonusModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/bonuses/discount_bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.DiscountBonusModel.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/bonuses/discount_bonus_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.DiscountBonusModel.getVariadicID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/bonuses/discount_bonus_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.DiscountBonusModel.setDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/bonuses/discount_bonus_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.DiscountBonusModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/bonuses/discount_bonus_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.DiscountBonusModel.setSelectedVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/bonuses/discount_bonus_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.DiscountBonusModel.setVariadicID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/bonuses/discount_bonus_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### holiday_ops.variadic_discount.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.variadic_discount.IItemsCache"
}

### holiday_ops.variadic_discount.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.variadic_discount.IItemsCache"
}

### holiday_ops.variadic_discount.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.variadic_discount.IItemsCache"
}

### holiday_ops.variadic_discount.VARIADIC_DISCOUNT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.variadic_discount.VariadicDiscount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_VariadicDiscount__getVehicleDiscounts", 
    "_itemsCache", 
    "getDiscountValue", 
    "getID", 
    "getSelectedVehicle", 
    "getTankLevel", 
    "getVehiclesByDiscount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.variadic_discount.VariadicDiscount._VariadicDiscount__getVehicleDiscounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.VariadicDiscount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/variadic_discount.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.VariadicDiscount.getDiscountValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.VariadicDiscount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/variadic_discount.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.VariadicDiscount.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.VariadicDiscount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/variadic_discount.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.VariadicDiscount.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.VariadicDiscount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/variadic_discount.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.VariadicDiscount.getTankLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.VariadicDiscount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/variadic_discount.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.VariadicDiscount.getVehiclesByDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.VariadicDiscount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/variadic_discount.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### holiday_ops.variadic_discount.createDiscountBonusModel

- Kind: function
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/variadic_discount.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### holiday_ops.variadic_discount.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.variadic_discount.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.variadic_discount.range"
}

### holiday_ops.variadic_discount.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.variadic_discount.range"
}

### holiday_ops.variadic_discount.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.variadic_discount.range"
}

### holiday_ops.variadic_discount.updateSelectedVehicleForBonus

- Kind: function
- Signature: (bonusModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/variadic_discount.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.variadic_discount.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.variadic_discount.DiscountBonusModel — DECLARES_METHOD → holiday_ops.variadic_discount.DiscountBonusModel._initialize (Runtime class dictionary)
- holiday_ops.variadic_discount.DiscountBonusModel — DECLARES_METHOD → holiday_ops.variadic_discount.DiscountBonusModel.getDiscount (Runtime class dictionary)
- holiday_ops.variadic_discount.DiscountBonusModel — DECLARES_METHOD → holiday_ops.variadic_discount.DiscountBonusModel.getLevel (Runtime class dictionary)
- holiday_ops.variadic_discount.DiscountBonusModel — DECLARES_METHOD → holiday_ops.variadic_discount.DiscountBonusModel.getSelectedVehicle (Runtime class dictionary)
- holiday_ops.variadic_discount.DiscountBonusModel — DECLARES_METHOD → holiday_ops.variadic_discount.DiscountBonusModel.getVariadicID (Runtime class dictionary)
- holiday_ops.variadic_discount.DiscountBonusModel — DECLARES_METHOD → holiday_ops.variadic_discount.DiscountBonusModel.setDiscount (Runtime class dictionary)
- holiday_ops.variadic_discount.DiscountBonusModel — DECLARES_METHOD → holiday_ops.variadic_discount.DiscountBonusModel.setLevel (Runtime class dictionary)
- holiday_ops.variadic_discount.DiscountBonusModel — DECLARES_METHOD → holiday_ops.variadic_discount.DiscountBonusModel.setSelectedVehicle (Runtime class dictionary)
- holiday_ops.variadic_discount.DiscountBonusModel — DECLARES_METHOD → holiday_ops.variadic_discount.DiscountBonusModel.setVariadicID (Runtime class dictionary)
- holiday_ops.variadic_discount.DiscountBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- holiday_ops.variadic_discount.IItemsCache — DECLARES_METHOD → holiday_ops.variadic_discount.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.variadic_discount.IItemsCache — DECLARES_METHOD → holiday_ops.variadic_discount.IItemsCache.init (Runtime class dictionary)
- holiday_ops.variadic_discount.IItemsCache — DECLARES_METHOD → holiday_ops.variadic_discount.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.variadic_discount.IItemsCache — DECLARES_METHOD → holiday_ops.variadic_discount.IItemsCache.update (Runtime class dictionary)
- holiday_ops.variadic_discount.IItemsCache — DECLARES_PROPERTY → holiday_ops.variadic_discount.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.variadic_discount.IItemsCache — DECLARES_PROPERTY → holiday_ops.variadic_discount.IItemsCache.items (Runtime property descriptor)
- holiday_ops.variadic_discount.IItemsCache — DECLARES_PROPERTY → holiday_ops.variadic_discount.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.variadic_discount.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.variadic_discount.VariadicDiscount — DECLARES_METHOD → holiday_ops.variadic_discount.VariadicDiscount._VariadicDiscount__getVehicleDiscounts (Runtime class dictionary)
- holiday_ops.variadic_discount.VariadicDiscount — DECLARES_METHOD → holiday_ops.variadic_discount.VariadicDiscount.getDiscountValue (Runtime class dictionary)
- holiday_ops.variadic_discount.VariadicDiscount — DECLARES_METHOD → holiday_ops.variadic_discount.VariadicDiscount.getID (Runtime class dictionary)
- holiday_ops.variadic_discount.VariadicDiscount — DECLARES_METHOD → holiday_ops.variadic_discount.VariadicDiscount.getSelectedVehicle (Runtime class dictionary)
- holiday_ops.variadic_discount.VariadicDiscount — DECLARES_METHOD → holiday_ops.variadic_discount.VariadicDiscount.getTankLevel (Runtime class dictionary)
- holiday_ops.variadic_discount.VariadicDiscount — DECLARES_METHOD → holiday_ops.variadic_discount.VariadicDiscount.getVehiclesByDiscount (Runtime class dictionary)
- holiday_ops.variadic_discount.VariadicDiscount — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.variadic_discount.range — DECLARES_METHOD → holiday_ops.variadic_discount.range._newrange__getitem_slice (Runtime class dictionary)
- holiday_ops.variadic_discount.range — DECLARES_METHOD → holiday_ops.variadic_discount.range.count (Runtime class dictionary)
- holiday_ops.variadic_discount.range — DECLARES_METHOD → holiday_ops.variadic_discount.range.index (Runtime class dictionary)
- holiday_ops.variadic_discount.range — DECLARES_PROPERTY → holiday_ops.variadic_discount.range.start (Runtime property descriptor)
- holiday_ops.variadic_discount.range — DECLARES_PROPERTY → holiday_ops.variadic_discount.range.step (Runtime property descriptor)
- holiday_ops.variadic_discount.range — DECLARES_PROPERTY → holiday_ops.variadic_discount.range.stop (Runtime property descriptor)
- holiday_ops.variadic_discount.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- holiday_ops.variadic_discount — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.variadic_discount — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.variadic_discount — IMPORTS → holiday_ops_common.items.holiday_ops (Runtime module namespace reference)
- holiday_ops.variadic_discount — IMPORTS → logging (Runtime module namespace reference)
- holiday_ops.variadic_discount — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:49Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 37 relationships.
