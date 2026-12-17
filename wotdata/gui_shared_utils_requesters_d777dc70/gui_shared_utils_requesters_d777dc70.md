# gui.shared.utils.requesters runtime API

- Module: gui.shared.utils.requesters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:22Z
- Symbols: 317
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "BattleRoyaleRequester", 
    "BlueprintsRequester", 
    "DataRequestCtx", 
    "DataRequestsByIDProcessor", 
    "DossierRequester", 
    "EpicMetaGameRequester", 
    "GoodiesRequester", 
    "IntSettingsRequester", 
    "InventoryRequester", 
    "ItemsRequester", 
    "QuestsProgressRequester", 
    "REQ_CRITERIA", 
    "RankedRequester", 
    "RecycleBinRequester", 
    "RequestCriteria", 
    "RequestCtx", 
    "RequestsByIDProcessor", 
    "RequestsController", 
    "SessionStatsRequester", 
    "ShopRequester", 
    "StatsRequester", 
    "TokenRequester", 
    "TokenResponse", 
    "TokensRequester", 
    "VehicleRotationRequester", 
    "_rq_fini", 
    "absolute_import", 
    "abstract", 
    "achievements20_requester", 
    "anonymizer_requester", 
    "badges_requester", 
    "battle_pass_requester", 
    "blueprints_requester", 
    "common", 
    "fini", 
    "game_restrictions_requester", 
    "getDiffID", 
    "getTokenRequester", 
    "gift_system_requester", 
    "offers_requester", 
    "quest_deltas_settings", 
    "recycle_bin_requester", 
    "session_stats_requester", 
    "token", 
    "tokens_requester", 
    "vehicle_items_getter", 
    "vehicle_rotation_requester"
  ]
}

### gui.shared.utils.requesters.BlueprintsRequester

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

### gui.shared.utils.requesters.BlueprintsRequester._BlueprintsRequester__bpfDecoder

- Kind: method
- Signature: (cls, blueprintData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester._BlueprintsRequester__createLayoutData

- Kind: method
- Signature: (self, vehicleCD, vLevel, hasBlueprints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester._BlueprintsRequester__getAllyConversionCoefs

- Kind: method
- Signature: (self, vehicleCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester._bpfConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester"
}

### gui.shared.utils.requesters.BlueprintsRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.calculateCost

- Kind: method
- Signature: (self, oldCost, discount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.canConvertToVehicleFragment

- Kind: method
- Signature: (self, vehicleCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.getAllNationalFragmentsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.getBlueprintCount

- Kind: method
- Signature: (self, vehicleCD, vLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.getBlueprintData

- Kind: method
- Signature: (self, vehicleCD, vLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.getBlueprintDiscount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.getConvertibleFragmentCount

- Kind: method
- Signature: (self, vehicleCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.getFragmentDiscountAndCost

- Kind: method
- Signature: (self, vehicleCD, vLevel, xpFullCost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.getIntelligenceCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.getLayout

- Kind: method
- Signature: (self, vehicleCD, vLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.getNationalAllianceFragments

- Kind: method
- Signature: (self, fragmentCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.getNationalFragments

- Kind: method
- Signature: (self, fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.getNationalRequiredOptions

- Kind: method
- Signature: (self, fragmentCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.getRequiredCountAndDiscount

- Kind: method
- Signature: (self, vehicleCD, vLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.getRequiredIntelligenceAndNational

- Kind: method
- Signature: (self, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.hasBlueprintsOrFragments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.hasUniversalFragments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.isBlueprintsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.BlueprintsRequester.isLastFragment

- Kind: method
- Signature: (self, totalCount, filledCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.BlueprintsRequester", 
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

### gui.shared.utils.requesters.DataRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "stopProcessing"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

### gui.shared.utils.requesters.DataRequestCtx.stopProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DataRequestCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.DataRequestsByIDProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_doCall", 
    "_onResponseReceived"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
  ]
}

### gui.shared.utils.requesters.DataRequestsByIDProcessor._doCall

- Kind: method
- Signature: (self, method, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DataRequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.DataRequestsByIDProcessor._onResponseReceived

- Kind: method
- Signature: (self, requestID, result, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DataRequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "result", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.DossierRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_requestCache", 
    "closeUserDossier", 
    "getUserDossierRequester", 
    "getVehDossiersIterator", 
    "getVehicleDossier", 
    "onCenterIsLongDisconnected"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IDossierRequester"
  ]
}

### gui.shared.utils.requesters.DossierRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/DossierRequester.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.DossierRequester.closeUserDossier

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/DossierRequester.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.DossierRequester.getUserDossierRequester

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/DossierRequester.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.DossierRequester.getVehDossiersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/DossierRequester.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.DossierRequester.getVehicleDossier

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/DossierRequester.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.DossierRequester.onCenterIsLongDisconnected

- Kind: method
- Signature: (self, isLongDisconnected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLongDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/DossierRequester.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.GoodiesRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "getActiveClanReserves", 
    "goodies"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IGoodiesRequester"
  ]
}

### gui.shared.utils.requesters.GoodiesRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/GoodiesRequester.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.GoodiesRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/GoodiesRequester.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.GoodiesRequester.getActiveClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/GoodiesRequester.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.GoodiesRequester.goodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester"
}

### gui.shared.utils.requesters.InventoryRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "CUSTOMIZATION_PROGRESS_DATA", 
    "ITEM_DATA", 
    "OUTFIT_DATA", 
    "TMAN_DATA", 
    "VEH_DATA", 
    "_InventoryRequester__getC11nItemNoveltyDataForVehicle", 
    "_InventoryRequester__getCrewSkinsData", 
    "_InventoryRequester__getCustomizationsData", 
    "_InventoryRequester__getItemsData", 
    "_InventoryRequester__getMaker", 
    "_InventoryRequester__getNewCustomizationsItemsData", 
    "_InventoryRequester__getTankmanData", 
    "_InventoryRequester__getTankmenData", 
    "_InventoryRequester__getVehiclesData", 
    "_InventoryRequester__makeItem", 
    "_InventoryRequester__makeOutfit", 
    "_InventoryRequester__makeSimpleItem", 
    "_InventoryRequester__makeTankman", 
    "_InventoryRequester__makeVehicle", 
    "_InventoryRequester__updateC11nProgressionDataForItem", 
    "_requestCache", 
    "_response", 
    "clear", 
    "getC11nItemAppliedOnVehicleCount", 
    "getC11nItemAppliedVehicles", 
    "getC11nItemNoveltyData", 
    "getC11nItemsNoveltyCounters", 
    "getC11nProgressionData", 
    "getC11nProgressionDataForItem", 
    "getC11nProgressionDataForVehicle", 
    "getC11nSerialNumber", 
    "getDynSlotTypeID", 
    "getFreeSlots", 
    "getInstalledEnhancements", 
    "getInvIDsIterator", 
    "getInventoryEnhancements", 
    "getItemData", 
    "getItems", 
    "getItemsData", 
    "getIventoryVehiclesCDs", 
    "getOutfitData", 
    "getPreviousItem", 
    "getTankmanData", 
    "getVehExtData", 
    "getVehPostProgression", 
    "getVehPostProgressionFeaturesListByCD", 
    "getVehicleData", 
    "initC11nItemsNoveltyData", 
    "invalidateItem", 
    "updateC11nItemNoveltyData", 
    "updateC11nProgressionData", 
    "updateC11nProgressionDataForItem"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IInventoryRequester"
  ]
}

### gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getC11nItemNoveltyDataForVehicle

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getCrewSkinsData

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getCustomizationsData

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getItemsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "compactDescr"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getMaker

- Kind: method
- Signature: (self, itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getNewCustomizationsItemsData

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getTankmanData

- Kind: method
- Signature: (self, tankmanItemsData, invID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanItemsData", 
      "invID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getTankmenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inventoryID"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getVehiclesData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inventoryID"
    ], 
    "code_flags": 81923, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester._InventoryRequester__makeItem

- Kind: method
- Signature: (self, itemTypeID, invDataIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "invDataIdx"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester._InventoryRequester__makeOutfit

- Kind: method
- Signature: (self, intCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "season"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester._InventoryRequester__makeSimpleItem

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester._InventoryRequester__makeTankman

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tmanInvID"
    ], 
    "code_flags": 81923, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester._InventoryRequester__makeVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 81923, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester._InventoryRequester__updateC11nProgressionDataForItem

- Kind: method
- Signature: (self, itemIntCD, itemData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemIntCD", 
      "itemData"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 81923, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resID", 
      "invData", 
      "callback"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getC11nItemAppliedOnVehicleCount

- Kind: method
- Signature: (self, itemCD, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemCD", 
      "vehicleIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getC11nItemAppliedVehicles

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getC11nItemNoveltyData

- Kind: method
- Signature: (self, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getC11nItemsNoveltyCounters

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getC11nProgressionData

- Kind: method
- Signature: (self, itemIntCD, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemIntCD", 
      "vehicleIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getC11nProgressionDataForItem

- Kind: method
- Signature: (self, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getC11nProgressionDataForVehicle

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getC11nSerialNumber

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getDynSlotTypeID

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getFreeSlots

- Kind: method
- Signature: (self, vehiclesSlots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehiclesSlots"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getInstalledEnhancements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getInvIDsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getInventoryEnhancements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getItemData

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "dataIdx"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getItemsData

- Kind: method
- Signature: (self, itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getIventoryVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getOutfitData

- Kind: method
- Signature: (self, intCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "season"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getPreviousItem

- Kind: method
- Signature: (self, itemTypeID, invDataIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "invDataIdx"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getTankmanData

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tmanInvID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getVehExtData

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getVehPostProgression

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getVehPostProgressionFeaturesListByCD

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.getVehicleData

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.initC11nItemsNoveltyData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.invalidateItem

- Kind: method
- Signature: (self, itemTypeID, invIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "invIdx"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.updateC11nItemNoveltyData

- Kind: method
- Signature: (self, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.updateC11nProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.InventoryRequester.updateC11nProgressionDataForItem

- Kind: method
- Signature: (self, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RecycleBinRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_requestCache", 
    "getTankman", 
    "getTankmen", 
    "getVehicleRestoreInfo", 
    "getVehiclesIntCDs", 
    "recycleBin", 
    "vehiclesBuffer"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IRecycleBinRequester"
  ]
}

### gui.shared.utils.requesters.RecycleBinRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RecycleBinRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/recycle_bin_requester.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RecycleBinRequester.getTankman

- Kind: method
- Signature: (self, invID, maxDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RecycleBinRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "invID", 
      "maxDuration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/recycle_bin_requester.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RecycleBinRequester.getTankmen

- Kind: method
- Signature: (self, maxDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RecycleBinRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "maxDuration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/recycle_bin_requester.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RecycleBinRequester.getVehicleRestoreInfo

- Kind: method
- Signature: (self, intCD, restoreDuration, restoreCooldown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RecycleBinRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "restoreDuration", 
      "restoreCooldown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/recycle_bin_requester.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RecycleBinRequester.getVehiclesIntCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RecycleBinRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/recycle_bin_requester.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RecycleBinRequester.recycleBin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RecycleBinRequester"
}

### gui.shared.utils.requesters.RecycleBinRequester.vehiclesBuffer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RecycleBinRequester"
}

### gui.shared.utils.requesters.RequestCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.RequestCriteria.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RequestCriteria"
}

### gui.shared.utils.requesters.RequestCriteria.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestCriteria.getIntCDProtector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestCriteria.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_callback", 
    "_waitingID", 
    "clear", 
    "getCooldown", 
    "getRequestType", 
    "getSingulizerKey", 
    "getWaitingID", 
    "isProcessing", 
    "onResponseReceived", 
    "setWaitingID", 
    "startProcessing", 
    "stopProcessing"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.RequestCtx.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestCtx.getSingulizerKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestCtx.getWaitingID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestCtx.isProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestCtx.onResponseReceived

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestCtx.setWaitingID

- Kind: method
- Signature: (self, waitingID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waitingID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestCtx.startProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestCtx", 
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
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestCtx.stopProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "errorCode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_doCall", 
    "_getSenderMethod", 
    "_makeResponse", 
    "_onResponseReceived", 
    "_sendNextRequest", 
    "_sendRequest", 
    "_startProcessing", 
    "_stopProcessing", 
    "doRawRequest", 
    "doRequest", 
    "doRequestChain", 
    "doRequestChainEx", 
    "doRequestEx", 
    "fini", 
    "getSender", 
    "init", 
    "stopProcessing", 
    "stopWithFailure"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.RequestsByIDProcessor._doCall

- Kind: method
- Signature: (self, method, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor._getSenderMethod

- Kind: method
- Signature: (self, sender, methodName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sender", 
      "methodName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor._makeResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "txtMsg", 
      "data", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor._onResponseReceived

- Kind: method
- Signature: (self, requestID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "result"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor._sendNextRequest

- Kind: method
- Signature: (self, ctx, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "chain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor._sendRequest

- Kind: method
- Signature: (self, ctx, methodName, chain, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "methodName", 
      "chain"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor._startProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor._stopProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "reason", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor.doRawRequest

- Kind: method
- Signature: (self, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "methodName"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor.doRequest

- Kind: method
- Signature: (self, ctx, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "methodName"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor.doRequestChain

- Kind: method
- Signature: (self, ctx, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "chain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor.doRequestChainEx

- Kind: method
- Signature: (self, ctx, callback, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "chain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor.doRequestEx

- Kind: method
- Signature: (self, ctx, callback, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "methodName"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor.getSender

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor.stopProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resCode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.RequestsByIDProcessor.stopWithFailure

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "reason", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.SessionStatsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SessionStatsRequester__getStats", 
    "_SessionStatsRequester__getWtr", 
    "_requestCache", 
    "getAccountStats", 
    "getAccountWtr", 
    "getStatsVehList", 
    "getVehiclesStats", 
    "settingsCore"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.ISessionStatsRequester"
  ]
}

### gui.shared.utils.requesters.SessionStatsRequester._SessionStatsRequester__getStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "arenaType", 
      "statsKind", 
      "isVehStats", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "dayStat", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.SessionStatsRequester._SessionStatsRequester__getWtr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "data", 
      "arenaType", 
      "statsKind", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.SessionStatsRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.SessionStatsRequester.getAccountStats

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.SessionStatsRequester.getAccountWtr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.SessionStatsRequester.getStatsVehList

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.SessionStatsRequester.getVehiclesStats

- Kind: method
- Signature: (self, arenaType, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaType", 
      "vehId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ShopRequester__applyGoodyToStudyCost", 
    "_ShopRequester__getDiscountsDescriptionsByTarget", 
    "_ShopRequester__getPriceWithDiscount", 
    "_ShopRequester__personalDiscountsByTarget", 
    "_preprocessValidData", 
    "_requestCache", 
    "_response", 
    "bestGoody", 
    "clear", 
    "customRoleSlotChangeCost", 
    "getPersonalVehicleDiscountPrice", 
    "getPetCostWithDiscount", 
    "getPremiumCostWithDiscount", 
    "getTankmanCostItemPrices", 
    "getTankmanCostWithGoodyDiscount", 
    "getValue", 
    "getVehicleDiscountDescriptions", 
    "getVehicleSlotsItemPrice", 
    "getVehicleSlotsPrice", 
    "isActionOnPremium", 
    "personalPetDiscounts", 
    "personalPremiumPacketsDiscounts", 
    "personalSlotDiscounts", 
    "personalTankmanDiscounts", 
    "personalVehicleDiscounts"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
    "skeletons.gui.shared.utils.requesters.IShopRequester"
  ]
}

### gui.shared.utils.requesters.ShopRequester._ShopRequester__applyGoodyToStudyCost

- Kind: method
- Signature: (self, prices, goody)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prices", 
      "goody"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester._ShopRequester__getDiscountsDescriptionsByTarget

- Kind: method
- Signature: (self, targetType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester._ShopRequester__getPriceWithDiscount

- Kind: method
- Signature: (price, resourceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "price", 
      "resourceData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester._ShopRequester__personalDiscountsByTarget

- Kind: method
- Signature: (self, targetType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resID", 
      "invData", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.bestGoody

- Kind: method
- Signature: (self, goodies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodies"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.customRoleSlotChangeCost

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "isRaw"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.getPersonalVehicleDiscountPrice

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.getPetCostWithDiscount

- Kind: method
- Signature: (self, petPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.getPremiumCostWithDiscount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "premiumPacketDiscounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.getTankmanCostItemPrices

- Kind: method
- Signature: (self, vehLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.getTankmanCostWithGoodyDiscount

- Kind: method
- Signature: (self, vehLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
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
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.getVehicleDiscountDescriptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.getVehicleSlotsItemPrice

- Kind: method
- Signature: (self, currentSlotsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentSlotsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.getVehicleSlotsPrice

- Kind: method
- Signature: (self, currentSlotsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentSlotsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.isActionOnPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.personalPetDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.personalPremiumPacketsDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.personalSlotDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.personalTankmanDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.personalVehicleDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester"
}

### gui.shared.utils.requesters.StatsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "SPA", 
    "_preprocessValidData", 
    "_requestCache", 
    "accountDossier", 
    "activePremiumExpiryTime", 
    "activePremiumType", 
    "actualBpcoin", 
    "actualCredits", 
    "actualCrystal", 
    "actualEquipCoin", 
    "actualEventCoin", 
    "actualFreeXP", 
    "actualGold", 
    "actualMoney", 
    "additionalXPCache", 
    "applyAdditionalWoTPlusXPCount", 
    "applyAdditionalXPCount", 
    "attributes", 
    "bpcoin", 
    "clanDBID", 
    "clanInfo", 
    "credits", 
    "crystal", 
    "dailyAppliedAdditionalXP", 
    "dailyPlayHours", 
    "denunciationsLeft", 
    "dummySessionStats", 
    "dynamicCurrencies", 
    "eliteVehicles", 
    "entitlements", 
    "equipCoin", 
    "eventCoin", 
    "freeTankmenLeft", 
    "freeVehiclesLeft", 
    "freeXP", 
    "getABGroup", 
    "getDailyTimeLimits", 
    "getDynamicMoney", 
    "getMapsBlackList", 
    "getMaxResearchedLevel", 
    "getMaxResearchedLevelByNations", 
    "getMoneyExt", 
    "getPlayTimeLimits", 
    "getTelecomBundleId", 
    "getWeeklyTimeLimits", 
    "getWeeklyVehicleCrystals", 
    "globalRating", 
    "globalVehicleLocks", 
    "gold", 
    "initialUnlocks", 
    "isActivePremium", 
    "isAnonymousRestricted", 
    "isEmergencyModeEnabled", 
    "isPremium", 
    "isResourcesConsumptionAllowed", 
    "isSsrPlayEnabled", 
    "isSubscriptionEnabled", 
    "isTeamKiller", 
    "lobbyContext", 
    "luiVersion", 
    "money", 
    "multipliedRankedVehicles", 
    "multipliedVehicles", 
    "oldVehInvIDs", 
    "piggyBank", 
    "playLimits", 
    "postProgressionXP", 
    "premiumInfo", 
    "prestigeMilestonesAchieved", 
    "restrictions", 
    "tankmenBerthsCount", 
    "todayPlayHours", 
    "totalPremiumExpiryTime", 
    "unlocks", 
    "vehicleSellsLeft", 
    "vehicleSlots", 
    "vehicleTypeLocks", 
    "vehiclesXPs", 
    "wallet", 
    "wotPlusController"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IStatsRequester"
  ]
}

### gui.shared.utils.requesters.StatsRequester.SPA

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.accountDossier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.activePremiumExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.activePremiumType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.actualBpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.actualCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.actualCrystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.actualEquipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.actualEventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.actualFreeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.actualGold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.actualMoney

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.additionalXPCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.applyAdditionalWoTPlusXPCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.applyAdditionalXPCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.attributes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.clanDBID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.clanInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.dailyAppliedAdditionalXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.dailyPlayHours

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.denunciationsLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.dummySessionStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.dynamicCurrencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.eliteVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.entitlements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.freeTankmenLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.freeVehiclesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.getABGroup

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.getDailyTimeLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.getDynamicMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.getMapsBlackList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.getMaxResearchedLevel

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.getMaxResearchedLevelByNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.getMoneyExt

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.getPlayTimeLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.getTelecomBundleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.getWeeklyTimeLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.getWeeklyVehicleCrystals

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.globalRating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.globalVehicleLocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.initialUnlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.isActivePremium

- Kind: method
- Signature: (self, checkPremiumType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkPremiumType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.isAnonymousRestricted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.isEmergencyModeEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.isResourcesConsumptionAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.isSsrPlayEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.isSubscriptionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.luiVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.money

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.multipliedRankedVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.multipliedVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.oldVehInvIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.piggyBank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.playLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.postProgressionXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.premiumInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.prestigeMilestonesAchieved

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.restrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.tankmenBerthsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.todayPlayHours

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.totalPremiumExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.unlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.vehicleSellsLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.vehicleSlots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.vehicleTypeLocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.vehiclesXPs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester"
}

### gui.shared.utils.requesters.TokenRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_TokenRequester__clearTimeoutCb", 
    "_TokenRequester__idsGen", 
    "_TokenRequester__onTimeout", 
    "_getRequester", 
    "_loadTimeout", 
    "_onTokenReceived", 
    "canAllowRequest", 
    "clear", 
    "getReqCoolDown", 
    "isInProcess", 
    "lastResponseDelta", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.TokenRequester._TokenRequester__clearTimeoutCb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokenRequester._TokenRequester__onTimeout

- Kind: method
- Signature: (self, requestID, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokenRequester._getRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokenRequester._loadTimeout

- Kind: method
- Signature: (self, requestID, tokenType, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "tokenType", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokenRequester._onTokenReceived

- Kind: method
- Signature: (self, requestID, tokenType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "tokenType", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokenRequester.canAllowRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokenRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokenRequester.getReqCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokenRequester.isInProcess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokenRequester.lastResponseDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokenRequester.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.TokenResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_databaseID", 
    "_error", 
    "_receivedAt", 
    "_token", 
    "clear", 
    "getDatabaseID", 
    "getError", 
    "getToken", 
    "hasError", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.TokenResponse.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenResponse.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokenResponse.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenResponse.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokenResponse.getError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenResponse.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokenResponse.getToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenResponse.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokenResponse.hasError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenResponse.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokenResponse.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenResponse.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_TokensRequester__clearLootBoxes", 
    "_TokensRequester__createLootBoxes", 
    "_TokensRequester__requestTokensCache", 
    "_TokensRequester__updateLootBoxes", 
    "_preprocessValidData", 
    "_requestCache", 
    "clear", 
    "getAttemptsAfterGuaranteedRewards", 
    "getAttemptsAfterRewardsWithBonusProbability", 
    "getFreeLootBoxes", 
    "getLastViewedProgress", 
    "getLootBoxByID", 
    "getLootBoxByTokenID", 
    "getLootBoxRerollHistory", 
    "getLootBoxes", 
    "getLootBoxesCountByType", 
    "getLootBoxesStats", 
    "getRerollState", 
    "getToken", 
    "getTokenCount", 
    "getTokenExpiryTime", 
    "getTokenInfo", 
    "getTokens", 
    "getTokensByPrefixAndPostfix", 
    "hasTokenCountChanged", 
    "isTokenAvailable", 
    "itemsFactory", 
    "lobbyContext", 
    "markTokenProgressAsViewed", 
    "onDisconnected", 
    "updateAllLootBoxes"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.ITokensRequester"
  ]
}

### gui.shared.utils.requesters.TokensRequester._TokensRequester__clearLootBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "isRemove"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester._TokensRequester__createLootBoxes

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester._TokensRequester__requestTokensCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester._TokensRequester__updateLootBoxes

- Kind: method
- Signature: (self, tokensCache, rerollHistory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokensCache", 
      "rerollHistory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester._requestCache

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.TokensRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.getAttemptsAfterGuaranteedRewards

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "box"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.getAttemptsAfterRewardsWithBonusProbability

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "box"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.getFreeLootBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.getLastViewedProgress

- Kind: method
- Signature: (self, tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.getLootBoxByID

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.getLootBoxByTokenID

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.getLootBoxRerollHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.getLootBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.getLootBoxesCountByType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.getLootBoxesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.getRerollState

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.getToken

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.getTokenCount

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.getTokenExpiryTime

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.getTokenInfo

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.getTokensByPrefixAndPostfix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "postfix"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.hasTokenCountChanged

- Kind: method
- Signature: (self, tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.isTokenAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.markTokenProgressAsViewed

- Kind: method
- Signature: (self, tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.TokensRequester.updateAllLootBoxes

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.VehicleRotationRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_groupLocks", 
    "_requestCache", 
    "getBattlesCount", 
    "getGroupNum", 
    "isGroupLocked", 
    "isInfinite", 
    "unlockedBy"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IVehicleRotationRequester"
  ]
}

### gui.shared.utils.requesters.VehicleRotationRequester._groupLocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.VehicleRotationRequester"
}

### gui.shared.utils.requesters.VehicleRotationRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.VehicleRotationRequester.getBattlesCount

- Kind: method
- Signature: (self, groupNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.VehicleRotationRequester.getGroupNum

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.VehicleRotationRequester.isGroupLocked

- Kind: method
- Signature: (self, groupNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.VehicleRotationRequester.isInfinite

- Kind: method
- Signature: (self, groupNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.VehicleRotationRequester.unlockedBy

- Kind: method
- Signature: (self, groupNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters._rq_fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/__init__.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.getDiffID

- Kind: function
- Signature: (itemdID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemdID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.getTokenRequester

- Kind: function
- Signature: (tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester._BlueprintsRequester__bpfDecoder (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester._BlueprintsRequester__createLayoutData (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester._BlueprintsRequester__getAllyConversionCoefs (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.calculateCost (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.canConvertToVehicleFragment (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.getAllNationalFragmentsData (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.getBlueprintCount (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.getBlueprintData (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.getBlueprintDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.getConvertibleFragmentCount (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.getFragmentDiscountAndCost (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.getIntelligenceCount (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.getLayout (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.getNationalAllianceFragments (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.getNationalFragments (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.getNationalRequiredOptions (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.getRequiredCountAndDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.getRequiredIntelligenceAndNational (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.hasBlueprintsOrFragments (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.hasUniversalFragments (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.isBlueprintsAvailable (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_METHOD → gui.shared.utils.requesters.BlueprintsRequester.isLastFragment (Runtime class dictionary)
- gui.shared.utils.requesters.BlueprintsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.BlueprintsRequester._bpfConfig (Runtime property descriptor)
- gui.shared.utils.requesters.BlueprintsRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.BlueprintsRequester — INHERITS → skeletons.gui.shared.utils.requesters.IBlueprintsRequester (Runtime class __bases__)
- gui.shared.utils.requesters.DataRequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.DataRequestCtx.stopProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.DataRequestCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.shared.utils.requesters.DataRequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.DataRequestsByIDProcessor._doCall (Runtime class dictionary)
- gui.shared.utils.requesters.DataRequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.DataRequestsByIDProcessor._onResponseReceived (Runtime class dictionary)
- gui.shared.utils.requesters.DataRequestsByIDProcessor — INHERITS → gui.shared.utils.requesters.abstract.RequestsByIDProcessor (Runtime class __bases__)
- gui.shared.utils.requesters.DossierRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.closeUserDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.getUserDossierRequester (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.getVehDossiersIterator (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.getVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.onCenterIsLongDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.DossierRequester — INHERITS → skeletons.gui.shared.utils.requesters.IDossierRequester (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.getActiveClanReserves (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.GoodiesRequester.goodies (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester — INHERITS → skeletons.gui.shared.utils.requesters.IGoodiesRequester (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getC11nItemNoveltyDataForVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getCrewSkinsData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getCustomizationsData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getItemsData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getMaker (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getNewCustomizationsItemsData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getTankmanData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getTankmenData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester._InventoryRequester__getVehiclesData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester._InventoryRequester__makeItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester._InventoryRequester__makeOutfit (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester._InventoryRequester__makeSimpleItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester._InventoryRequester__makeTankman (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester._InventoryRequester__makeVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester._InventoryRequester__updateC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester._response (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getC11nItemAppliedOnVehicleCount (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getC11nItemAppliedVehicles (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getC11nItemNoveltyData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getC11nItemsNoveltyCounters (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getC11nProgressionData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getC11nProgressionDataForVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getC11nSerialNumber (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getDynSlotTypeID (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getFreeSlots (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getInstalledEnhancements (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getInvIDsIterator (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getInventoryEnhancements (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getItemData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getItems (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getItemsData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getIventoryVehiclesCDs (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getOutfitData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getPreviousItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getTankmanData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getVehExtData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getVehPostProgression (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getVehPostProgressionFeaturesListByCD (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.getVehicleData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.initC11nItemsNoveltyData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.invalidateItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.updateC11nItemNoveltyData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.updateC11nProgressionData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.updateC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester — INHERITS → skeletons.gui.shared.utils.requesters.IInventoryRequester (Runtime class __bases__)
- gui.shared.utils.requesters.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.requesters.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.utils.requesters.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.requesters.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.utils.requesters.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.requesters.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.utils.requesters.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.requesters.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.utils.requesters.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.requesters.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.utils.requesters.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.requesters.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.utils.requesters.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.requesters.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.utils.requesters.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.RecycleBinRequester — DECLARES_METHOD → gui.shared.utils.requesters.RecycleBinRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.RecycleBinRequester — DECLARES_METHOD → gui.shared.utils.requesters.RecycleBinRequester.getTankman (Runtime class dictionary)
- gui.shared.utils.requesters.RecycleBinRequester — DECLARES_METHOD → gui.shared.utils.requesters.RecycleBinRequester.getTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.RecycleBinRequester — DECLARES_METHOD → gui.shared.utils.requesters.RecycleBinRequester.getVehicleRestoreInfo (Runtime class dictionary)
- gui.shared.utils.requesters.RecycleBinRequester — DECLARES_METHOD → gui.shared.utils.requesters.RecycleBinRequester.getVehiclesIntCDs (Runtime class dictionary)
- gui.shared.utils.requesters.RecycleBinRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RecycleBinRequester.recycleBin (Runtime property descriptor)
- gui.shared.utils.requesters.RecycleBinRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.RecycleBinRequester.vehiclesBuffer (Runtime property descriptor)
- gui.shared.utils.requesters.RecycleBinRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.RecycleBinRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRecycleBinRequester (Runtime class __bases__)
- gui.shared.utils.requesters.RequestCriteria — DECLARES_METHOD → gui.shared.utils.requesters.RequestCriteria.getConditions (Runtime class dictionary)
- gui.shared.utils.requesters.RequestCriteria — DECLARES_METHOD → gui.shared.utils.requesters.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.shared.utils.requesters.RequestCriteria — DECLARES_METHOD → gui.shared.utils.requesters.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.shared.utils.requesters.RequestCriteria — DECLARES_PROPERTY → gui.shared.utils.requesters.RequestCriteria.conditions (Runtime property descriptor)
- gui.shared.utils.requesters.RequestCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.RequestCtx.clear (Runtime class dictionary)
- gui.shared.utils.requesters.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.RequestCtx.getCooldown (Runtime class dictionary)
- gui.shared.utils.requesters.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.RequestCtx.getRequestType (Runtime class dictionary)
- gui.shared.utils.requesters.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.RequestCtx.getSingulizerKey (Runtime class dictionary)
- gui.shared.utils.requesters.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.RequestCtx.getWaitingID (Runtime class dictionary)
- gui.shared.utils.requesters.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.RequestCtx.isProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.RequestCtx.onResponseReceived (Runtime class dictionary)
- gui.shared.utils.requesters.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.RequestCtx.setWaitingID (Runtime class dictionary)
- gui.shared.utils.requesters.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.RequestCtx.startProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.RequestCtx.stopProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.RequestCtx — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor._doCall (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor._getSenderMethod (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor._makeResponse (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor._onResponseReceived (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor._sendNextRequest (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor._sendRequest (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor._startProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor._stopProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor.doRawRequest (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor.doRequest (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor.doRequestChain (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor.doRequestChainEx (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor.doRequestEx (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor.fini (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor.getSender (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor.init (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor.stopProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.RequestsByIDProcessor.stopWithFailure (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsByIDProcessor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.SessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.SessionStatsRequester._SessionStatsRequester__getStats (Runtime class dictionary)
- gui.shared.utils.requesters.SessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.SessionStatsRequester._SessionStatsRequester__getWtr (Runtime class dictionary)
- gui.shared.utils.requesters.SessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.SessionStatsRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.SessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.SessionStatsRequester.getAccountStats (Runtime class dictionary)
- gui.shared.utils.requesters.SessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.SessionStatsRequester.getAccountWtr (Runtime class dictionary)
- gui.shared.utils.requesters.SessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.SessionStatsRequester.getStatsVehList (Runtime class dictionary)
- gui.shared.utils.requesters.SessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.SessionStatsRequester.getVehiclesStats (Runtime class dictionary)
- gui.shared.utils.requesters.SessionStatsRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.SessionStatsRequester — INHERITS → skeletons.gui.shared.utils.requesters.ISessionStatsRequester (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._ShopRequester__applyGoodyToStudyCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._ShopRequester__getDiscountsDescriptionsByTarget (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._ShopRequester__getPriceWithDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._ShopRequester__personalDiscountsByTarget (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._response (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.bestGoody (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.customRoleSlotChangeCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.getPersonalVehicleDiscountPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.getPetCostWithDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.getPremiumCostWithDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.getTankmanCostItemPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.getTankmanCostWithGoodyDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.getValue (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.getVehicleDiscountDescriptions (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.getVehicleSlotsItemPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.getVehicleSlotsPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.isActionOnPremium (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.personalPetDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.personalPremiumPacketsDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.personalSlotDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.personalTankmanDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.personalVehicleDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester — INHERITS → gui.shared.utils.requesters.ShopRequester.ShopCommonStats (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester — INHERITS → skeletons.gui.shared.utils.requesters.IShopRequester (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.getABGroup (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.getDailyTimeLimits (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.getDynamicMoney (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.getMapsBlackList (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.getMaxResearchedLevel (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.getMaxResearchedLevelByNations (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.getMoneyExt (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.getPlayTimeLimits (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.getTelecomBundleId (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.getWeeklyTimeLimits (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.getWeeklyVehicleCrystals (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.isActivePremium (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.SPA (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.accountDossier (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.activePremiumExpiryTime (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.activePremiumType (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.actualBpcoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.actualCredits (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.actualCrystal (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.actualEquipCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.actualEventCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.actualFreeXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.actualGold (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.actualMoney (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.additionalXPCache (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.applyAdditionalWoTPlusXPCount (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.applyAdditionalXPCount (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.attributes (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.bpcoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.clanDBID (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.clanInfo (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.credits (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.crystal (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.dailyAppliedAdditionalXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.dailyPlayHours (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.denunciationsLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.dummySessionStats (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.dynamicCurrencies (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.eliteVehicles (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.entitlements (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.equipCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.eventCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.freeTankmenLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.freeVehiclesLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.freeXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.globalRating (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.globalVehicleLocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.gold (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.initialUnlocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.isAnonymousRestricted (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.isEmergencyModeEnabled (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.isPremium (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.isResourcesConsumptionAllowed (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.isSsrPlayEnabled (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.isSubscriptionEnabled (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.isTeamKiller (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.luiVersion (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.money (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.multipliedRankedVehicles (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.multipliedVehicles (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.oldVehInvIDs (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.piggyBank (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.playLimits (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.postProgressionXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.premiumInfo (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.prestigeMilestonesAchieved (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.restrictions (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.tankmenBerthsCount (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.todayPlayHours (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.totalPremiumExpiryTime (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.unlocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.vehicleSellsLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.vehicleSlots (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.vehicleTypeLocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.vehiclesXPs (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester — INHERITS → skeletons.gui.shared.utils.requesters.IStatsRequester (Runtime class __bases__)
- gui.shared.utils.requesters.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester._TokenRequester__clearTimeoutCb (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester._TokenRequester__onTimeout (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester._getRequester (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester._loadTimeout (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester._onTokenReceived (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.canAllowRequest (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.getReqCoolDown (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.isInProcess (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.lastResponseDelta (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.request (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenResponse.clear (Runtime class dictionary)
- gui.shared.utils.requesters.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenResponse.getDatabaseID (Runtime class dictionary)
- gui.shared.utils.requesters.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenResponse.getError (Runtime class dictionary)
- gui.shared.utils.requesters.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenResponse.getToken (Runtime class dictionary)
- gui.shared.utils.requesters.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenResponse.hasError (Runtime class dictionary)
- gui.shared.utils.requesters.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenResponse.isValid (Runtime class dictionary)
- gui.shared.utils.requesters.TokenResponse — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester._TokensRequester__clearLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester._TokensRequester__createLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester._TokensRequester__requestTokensCache (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester._TokensRequester__updateLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.getAttemptsAfterGuaranteedRewards (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.getAttemptsAfterRewardsWithBonusProbability (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.getFreeLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.getLastViewedProgress (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.getLootBoxByID (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.getLootBoxByTokenID (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.getLootBoxRerollHistory (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.getLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.getLootBoxesCountByType (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.getLootBoxesStats (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.getRerollState (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.getToken (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.getTokenCount (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.getTokenExpiryTime (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.getTokenInfo (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.getTokens (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.getTokensByPrefixAndPostfix (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.hasTokenCountChanged (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.isTokenAvailable (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.markTokenProgressAsViewed (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.onDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokensRequester.updateAllLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.TokensRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.TokensRequester — INHERITS → skeletons.gui.shared.utils.requesters.ITokensRequester (Runtime class __bases__)
- gui.shared.utils.requesters.VehicleRotationRequester — DECLARES_METHOD → gui.shared.utils.requesters.VehicleRotationRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.VehicleRotationRequester — DECLARES_METHOD → gui.shared.utils.requesters.VehicleRotationRequester.getBattlesCount (Runtime class dictionary)
- gui.shared.utils.requesters.VehicleRotationRequester — DECLARES_METHOD → gui.shared.utils.requesters.VehicleRotationRequester.getGroupNum (Runtime class dictionary)
- gui.shared.utils.requesters.VehicleRotationRequester — DECLARES_METHOD → gui.shared.utils.requesters.VehicleRotationRequester.isGroupLocked (Runtime class dictionary)
- gui.shared.utils.requesters.VehicleRotationRequester — DECLARES_METHOD → gui.shared.utils.requesters.VehicleRotationRequester.isInfinite (Runtime class dictionary)
- gui.shared.utils.requesters.VehicleRotationRequester — DECLARES_METHOD → gui.shared.utils.requesters.VehicleRotationRequester.unlockedBy (Runtime class dictionary)
- gui.shared.utils.requesters.VehicleRotationRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.VehicleRotationRequester._groupLocks (Runtime property descriptor)
- gui.shared.utils.requesters.VehicleRotationRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.VehicleRotationRequester — INHERITS → skeletons.gui.shared.utils.requesters.IVehicleRotationRequester (Runtime class __bases__)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.BattleRoyaleRequester (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.EpicMetaGameRequester (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.IntSettingsRequester (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.ItemsRequester (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.QuestsProgressRequester (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.RankedRequester (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.RequestsController (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.abstract (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.achievements20_requester (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.anonymizer_requester (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.badges_requester (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.battle_pass_requester (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.blueprints_requester (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.common (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.game_restrictions_requester (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.gift_system_requester (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.offers_requester (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.quest_deltas_settings (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.recycle_bin_requester (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.session_stats_requester (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.token (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.tokens_requester (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.vehicle_items_getter (Runtime module namespace reference)
- gui.shared.utils.requesters — IMPORTS → gui.shared.utils.requesters.vehicle_rotation_requester (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:22Z | runtime_introspection | Read-only REPL inventory: 317 symbols and 347 relationships.
