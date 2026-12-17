# gui.shared.utils.requesters.blueprints_requester runtime API

- Module: gui.shared.utils.requesters.blueprints_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:27Z
- Symbols: 153
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.blueprints_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "BlueprintTypes", 
    "BlueprintsRequester", 
    "IBlueprintsRequester", 
    "IItemsCache", 
    "ILobbyContext", 
    "IntelligenceDataFragment", 
    "Layout", 
    "NationalBlueprintFragment", 
    "OrderedDict", 
    "SPECIAL_BLUEPRINT_LEVEL", 
    "_BlueprintData", 
    "_DEFAULT_LAYOUT", 
    "_isUnsuitableForBlueprints", 
    "_logger", 
    "absolute_import", 
    "copy", 
    "defaultdict", 
    "dependency", 
    "division", 
    "getFragmentNationID", 
    "getFragmentType", 
    "getNationalFragmentCD", 
    "getUniqueBlueprints", 
    "getVehicleCD", 
    "getVehicleCDForIntelligence", 
    "getVehicleCDForNational", 
    "iteritems", 
    "logging", 
    "makeIntelligenceCD", 
    "makeNationalCD", 
    "namedtuple", 
    "nations", 
    "old_div", 
    "round_py2_style", 
    "round_py2_style_int", 
    "toIntFragmentCD", 
    "viewitems"
  ]
}

### gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

### gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintTypes

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_BlueprintsRequester__bpfDecoder", 
    "_BlueprintsRequester__createLayoutData", 
    "_BlueprintsRequester__getAllyConversionCoefs", 
    "_BlueprintsRequester__itemsCache", 
    "_BlueprintsRequester__lobbyContext", 
    "_bpfConfig", 
    "_preprocessValidData", 
    "_requestCache", 
    "calculateCost", 
    "canConvertToVehicleFragment", 
    "clear", 
    "getAllNationalFragmentsData", 
    "getBlueprintCount", 
    "getBlueprintData", 
    "getBlueprintDiscount", 
    "getConvertibleFragmentCount", 
    "getFragmentDiscountAndCost", 
    "getIntelligenceCount", 
    "getLayout", 
    "getNationalAllianceFragments", 
    "getNationalFragments", 
    "getNationalRequiredOptions", 
    "getRequiredCountAndDiscount", 
    "getRequiredIntelligenceAndNational", 
    "hasBlueprintsOrFragments", 
    "hasUniversalFragments", 
    "isBlueprintsAvailable", 
    "isLastFragment"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IBlueprintsRequester"
  ]
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._BlueprintsRequester__bpfDecoder

- Kind: method
- Signature: (cls, blueprintData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "blueprintData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._BlueprintsRequester__createLayoutData

- Kind: method
- Signature: (self, vehicleCD, vLevel, hasBlueprints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel", 
      "hasBlueprints"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._BlueprintsRequester__getAllyConversionCoefs

- Kind: method
- Signature: (self, vehicleCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vehicleLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._bpfConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.calculateCost

- Kind: method
- Signature: (self, oldCost, discount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldCost", 
      "discount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.canConvertToVehicleFragment

- Kind: method
- Signature: (self, vehicleCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vehicleLevel"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getAllNationalFragmentsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getBlueprintCount

- Kind: method
- Signature: (self, vehicleCD, vLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getBlueprintData

- Kind: method
- Signature: (self, vehicleCD, vLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getBlueprintDiscount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel", 
      "potentialFilledCount"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getConvertibleFragmentCount

- Kind: method
- Signature: (self, vehicleCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vehicleLevel"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getFragmentDiscountAndCost

- Kind: method
- Signature: (self, vehicleCD, vLevel, xpFullCost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel", 
      "xpFullCost"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getIntelligenceCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getLayout

- Kind: method
- Signature: (self, vehicleCD, vLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getNationalAllianceFragments

- Kind: method
- Signature: (self, fragmentCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fragmentCD", 
      "vehicleLevel"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getNationalFragments

- Kind: method
- Signature: (self, fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fragmentCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getNationalRequiredOptions

- Kind: method
- Signature: (self, fragmentCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fragmentCD", 
      "vehicleLevel"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getRequiredCountAndDiscount

- Kind: method
- Signature: (self, vehicleCD, vLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getRequiredIntelligenceAndNational

- Kind: method
- Signature: (self, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.hasBlueprintsOrFragments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.hasUniversalFragments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.isBlueprintsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.isLastFragment

- Kind: method
- Signature: (self, totalCount, filledCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "totalCount", 
      "filledCount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "calculateCost", 
    "canConvertToVehicleFragment", 
    "getAllNationalFragmentsData", 
    "getBlueprintCount", 
    "getBlueprintData", 
    "getBlueprintDiscount", 
    "getConvertibleFragmentCount", 
    "getFragmentDiscountAndCost", 
    "getIntelligenceCount", 
    "getLayout", 
    "getNationalAllianceFragments", 
    "getNationalFragments", 
    "getNationalRequiredOptions", 
    "getRequiredCountAndDiscount", 
    "getRequiredIntelligenceAndNational", 
    "hasBlueprintsOrFragments", 
    "hasUniversalFragments", 
    "isBlueprintsAvailable", 
    "isLastFragment"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.calculateCost

- Kind: method
- Signature: (self, oldCost, discount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldCost", 
      "discount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.canConvertToVehicleFragment

- Kind: method
- Signature: (self, vehicleCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vehicleLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getAllNationalFragmentsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getBlueprintCount

- Kind: method
- Signature: (self, vehicleCD, vLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getBlueprintData

- Kind: method
- Signature: (self, vehicleCD, vLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getBlueprintDiscount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel", 
      "potentialFilledCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getConvertibleFragmentCount

- Kind: method
- Signature: (self, vehicleCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vehicleLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getFragmentDiscountAndCost

- Kind: method
- Signature: (self, vehicleCD, vLevel, xpFullCost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel", 
      "xpFullCost"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getIntelligenceCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getLayout

- Kind: method
- Signature: (self, vehicleCD, vLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getNationalAllianceFragments

- Kind: method
- Signature: (self, fragmentCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fragmentCD", 
      "vehicleLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getNationalFragments

- Kind: method
- Signature: (self, fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fragmentCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getNationalRequiredOptions

- Kind: method
- Signature: (self, fragmentCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fragmentCD", 
      "vehicleLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getRequiredCountAndDiscount

- Kind: method
- Signature: (self, vehicleCD, vLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getRequiredIntelligenceAndNational

- Kind: method
- Signature: (self, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.hasBlueprintsOrFragments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.hasUniversalFragments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.isBlueprintsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.isLastFragment

- Kind: method
- Signature: (self, totalCount, filledCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "totalCount", 
      "filledCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IItemsCache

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

### gui.shared.utils.requesters.blueprints_requester.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IItemsCache"
}

### gui.shared.utils.requesters.blueprints_requester.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IItemsCache", 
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

### gui.shared.utils.requesters.blueprints_requester.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IItemsCache", 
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

### gui.shared.utils.requesters.blueprints_requester.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IItemsCache"
}

### gui.shared.utils.requesters.blueprints_requester.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IItemsCache", 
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

### gui.shared.utils.requesters.blueprints_requester.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IItemsCache", 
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

### gui.shared.utils.requesters.blueprints_requester.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IItemsCache"
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FTYPE", 
    "isUniversal", 
    "nationID"
  ], 
  "bases": [
    "blueprints.FragmentTypes.BlueprintFragment"
  ]
}

### gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment.isUniversal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment"
}

### gui.shared.utils.requesters.blueprints_requester.Layout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "LAYOUTS", 
    "_Layout__checkParams", 
    "_Layout__numberOfSetBits", 
    "asInt", 
    "calcEmptyfromInt", 
    "calcFilledfromInt", 
    "columns", 
    "emptyCount", 
    "filledCount", 
    "fromInt", 
    "layoutData", 
    "rows", 
    "stamps"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.blueprints_requester.Layout._Layout__checkParams

- Kind: method
- Signature: (packedLayout, length)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.Layout", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "packedLayout", 
      "length"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentLayouts.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.Layout._Layout__numberOfSetBits

- Kind: method
- Signature: (i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.Layout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "i"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentLayouts.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.Layout.asInt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.Layout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentLayouts.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.Layout.calcEmptyfromInt

- Kind: method
- Signature: (cls, packedLayout, length)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.Layout", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "packedLayout", 
      "length"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentLayouts.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.Layout.calcFilledfromInt

- Kind: method
- Signature: (cls, packedLayout, length)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.Layout", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "packedLayout", 
      "length"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentLayouts.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.Layout.emptyCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.Layout"
}

### gui.shared.utils.requesters.blueprints_requester.Layout.filledCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.Layout"
}

### gui.shared.utils.requesters.blueprints_requester.Layout.fromInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.Layout", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "packedLayout", 
      "length"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/blueprints/FragmentLayouts.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FTYPE", 
    "fromNation", 
    "isUniversal"
  ], 
  "bases": [
    "blueprints.FragmentTypes.BlueprintFragment"
  ]
}

### gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment.fromNation

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment.isUniversal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester._BlueprintData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BlueprintData(filledCount, totalCount, canConvert)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "canConvert", 
    "filledCount", 
    "totalCount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.blueprints_requester._BlueprintData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester._BlueprintData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester._BlueprintData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BlueprintData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester._BlueprintData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester._BlueprintData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BlueprintData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester._BlueprintData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.blueprints_requester._BlueprintData.canConvert

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester._BlueprintData"
}

### gui.shared.utils.requesters.blueprints_requester._BlueprintData.filledCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester._BlueprintData"
}

### gui.shared.utils.requesters.blueprints_requester._BlueprintData.totalCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester._BlueprintData"
}

### gui.shared.utils.requesters.blueprints_requester._isUnsuitableForBlueprints

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.shared.utils.requesters.blueprints_requester.copy

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.shared.utils.requesters.blueprints_requester.getFragmentNationID

- Kind: function
- Signature: (fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fragmentCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.getFragmentType

- Kind: function
- Signature: (ifragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ifragmentCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.getNationalFragmentCD

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.getUniqueBlueprints

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "blueprints", 
      "isFullNationCD"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.getVehicleCD

- Kind: function
- Signature: (fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fragmentCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.getVehicleCDForIntelligence

- Kind: function
- Signature: (fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fragmentCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.getVehicleCDForNational

- Kind: function
- Signature: (fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fragmentCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.blueprints_requester.makeIntelligenceCD

- Kind: function
- Signature: (vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.makeNationalCD

- Kind: function
- Signature: (vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.blueprints_requester.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/past/utils/__init__.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.round_py2_style

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.toIntFragmentCD

- Kind: function
- Signature: (fragment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fragment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.blueprints_requester.viewitems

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
    "first_line": 272, 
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

- gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._BlueprintsRequester__bpfDecoder (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._BlueprintsRequester__createLayoutData (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._BlueprintsRequester__getAllyConversionCoefs (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.calculateCost (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.canConvertToVehicleFragment (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getAllNationalFragmentsData (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getBlueprintCount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getBlueprintData (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getBlueprintDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getConvertibleFragmentCount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getFragmentDiscountAndCost (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getIntelligenceCount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getLayout (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getNationalAllianceFragments (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getNationalFragments (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getNationalRequiredOptions (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getRequiredCountAndDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getRequiredIntelligenceAndNational (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.hasBlueprintsOrFragments (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.hasUniversalFragments (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.isBlueprintsAvailable (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.isLastFragment (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._bpfConfig (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester — INHERITS → skeletons.gui.shared.utils.requesters.IBlueprintsRequester (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.calculateCost (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.canConvertToVehicleFragment (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getAllNationalFragmentsData (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getBlueprintCount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getBlueprintData (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getBlueprintDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getConvertibleFragmentCount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getFragmentDiscountAndCost (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getIntelligenceCount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getLayout (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getNationalAllianceFragments (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getNationalFragments (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getNationalRequiredOptions (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getRequiredCountAndDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getRequiredIntelligenceAndNational (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.hasBlueprintsOrFragments (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.hasUniversalFragments (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.isBlueprintsAvailable (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.isLastFragment (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.IItemsCache — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IItemsCache.fini (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IItemsCache — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IItemsCache.init (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IItemsCache — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IItemsCache — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IItemsCache.update (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.requesters.blueprints_requester.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.requesters.blueprints_requester.IItemsCache.items (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.requesters.blueprints_requester.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.update (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_PROPERTY → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — DECLARES_PROPERTY → gui.shared.utils.requesters.blueprints_requester.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment.isUniversal (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment — DECLARES_PROPERTY → gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment.nationID (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment — INHERITS → blueprints.FragmentTypes.BlueprintFragment (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.Layout — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.Layout._Layout__checkParams (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.Layout — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.Layout._Layout__numberOfSetBits (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.Layout — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.Layout.asInt (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.Layout — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.Layout.calcEmptyfromInt (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.Layout — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.Layout.calcFilledfromInt (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.Layout — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.Layout.fromInt (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.Layout — DECLARES_PROPERTY → gui.shared.utils.requesters.blueprints_requester.Layout.emptyCount (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.Layout — DECLARES_PROPERTY → gui.shared.utils.requesters.blueprints_requester.Layout.filledCount (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.Layout — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment.fromNation (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment.isUniversal (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment — INHERITS → blueprints.FragmentTypes.BlueprintFragment (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.OrderedDict.clear (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.OrderedDict.copy (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.OrderedDict.fromkeys (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.OrderedDict.items (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.OrderedDict.iteritems (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.OrderedDict.iterkeys (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.OrderedDict.itervalues (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.OrderedDict.keys (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.OrderedDict.move_to_end (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.OrderedDict.pop (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.OrderedDict.popitem (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.OrderedDict.setdefault (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.OrderedDict.update (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester.OrderedDict.values (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester._BlueprintData — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester._BlueprintData._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester._BlueprintData — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester._BlueprintData._make (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester._BlueprintData — DECLARES_METHOD → gui.shared.utils.requesters.blueprints_requester._BlueprintData._replace (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester._BlueprintData — DECLARES_PROPERTY → gui.shared.utils.requesters.blueprints_requester._BlueprintData.canConvert (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester._BlueprintData — DECLARES_PROPERTY → gui.shared.utils.requesters.blueprints_requester._BlueprintData.filledCount (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester._BlueprintData — DECLARES_PROPERTY → gui.shared.utils.requesters.blueprints_requester._BlueprintData.totalCount (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester._BlueprintData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.requesters.blueprints_requester — EXPOSES_RUNTIME_INSTANCE → blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- gui.shared.utils.requesters.blueprints_requester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.blueprints_requester — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.requesters.blueprints_requester — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.utils.requesters.blueprints_requester — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:27Z | runtime_introspection | Read-only REPL inventory: 153 symbols and 140 relationships.
