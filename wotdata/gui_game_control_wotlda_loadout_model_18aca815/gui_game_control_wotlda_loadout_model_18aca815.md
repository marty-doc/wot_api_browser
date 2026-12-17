# gui.game_control.wotlda.loadout_model runtime API

- Module: gui.game_control.wotlda.loadout_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:07Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### gui.game_control.wotlda.loadout_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "Any", 
    "BaseOptDeviceLoadoutModel", 
    "BaseOptDeviceLoadoutSchema", 
    "EQUIPMENT_ARCHETYPE_1", 
    "EQUIPMENT_ARCHETYPE_2", 
    "EQUIPMENT_ARCHETYPE_3", 
    "EQUIPMENT_NAME_TO_GENERIC_OPTIONAL_DEVICE_MAP", 
    "EmptyLoadoutField", 
    "EquipmentField", 
    "ExpectedArchetypes", 
    "LOADOUT_USAGE_PERCENTAGE", 
    "List", 
    "NullString", 
    "OneOfArchetypes", 
    "OptDeviceAssistType", 
    "Optional", 
    "PercentRange", 
    "PercentageField", 
    "Schema", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Union", 
    "VehicleIdField", 
    "VehicleLoadout", 
    "VehicleOptDeviceLoadoutsModel", 
    "VehicleOptDeviceLoadoutsSchema", 
    "_MODERNIZED_ARCHETYPES_TO_SIMPLE_DEVICES", 
    "_SIMPLE_DEVICES_TO_MODERNIZED_ARCHETYPES", 
    "absolute_import", 
    "baseOptDeviceLoadoutSchema", 
    "fields", 
    "models", 
    "utils", 
    "validate", 
    "vehicleOptDeviceLoadoutsSchema"
  ]
}

### gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getDeviceTierArchetype", 
    "equipmentArchetype1", 
    "equipmentArchetype2", 
    "equipmentArchetype3", 
    "getDevices", 
    "linkedVehicleID", 
    "usagePercentage"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel._getDeviceTierArchetype

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/loadout_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel.getDevices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "getModernized"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/wotlda/loadout_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### gui.game_control.wotlda.loadout_model.EQUIPMENT_ARCHETYPE_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wotlda.loadout_model.EQUIPMENT_ARCHETYPE_2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wotlda.loadout_model.EQUIPMENT_ARCHETYPE_3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wotlda.loadout_model.EmptyLoadoutField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "dict2model.fields.UniCapList"
  ]
}

### gui.game_control.wotlda.loadout_model.EmptyLoadoutField._convert

- Kind: method
- Signature: (self, incoming, skipValidation, converter, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.loadout_model.EmptyLoadoutField", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "incoming", 
      "skipValidation", 
      "converter"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/loadout_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.wotlda.loadout_model.EquipmentField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.game_control.wotlda.loadout_model.NullString"
  ]
}

### gui.game_control.wotlda.loadout_model.LOADOUT_USAGE_PERCENTAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wotlda.loadout_model.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### gui.game_control.wotlda.loadout_model.NullString

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_deserialize"
  ], 
  "bases": [
    "dict2model.fields.String"
  ]
}

### gui.game_control.wotlda.loadout_model.NullString._deserialize

- Kind: method
- Signature: (self, incoming, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.loadout_model.NullString", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/loadout_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.wotlda.loadout_model.OneOfArchetypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "dict2model.validate.OneOf"
  ]
}

### gui.game_control.wotlda.loadout_model.OptDeviceAssistType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMBINED", 
    "LINKED", 
    "NODATA", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.wotlda.loadout_model.PercentRange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "dict2model.validate.Range"
  ]
}

### gui.game_control.wotlda.loadout_model.PercentageField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_deserialize"
  ], 
  "bases": [
    "dict2model.fields.Float"
  ]
}

### gui.game_control.wotlda.loadout_model.PercentageField._deserialize

- Kind: method
- Signature: (self, incoming, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.loadout_model.PercentageField", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/loadout_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.wotlda.loadout_model.Schema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkUnknown", 
    "_deserialize", 
    "_deserializedValidators", 
    "_fields", 
    "_modelClass", 
    "_serialize", 
    "_serializedValidators", 
    "deserialize", 
    "serialize"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.game_control.wotlda.loadout_model.Schema._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.loadout_model.Schema", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/common/dict2model/schemas.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.wotlda.loadout_model.Schema._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.loadout_model.Schema", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/common/dict2model/schemas.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.wotlda.loadout_model.Schema.deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.loadout_model.Schema", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "silent", 
      "logError", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False", 
      "True", 
      "False"
    ], 
    "filename": "scripts/common/dict2model/schemas.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.wotlda.loadout_model.Schema.serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.loadout_model.Schema", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "silent", 
      "logError", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False", 
      "True", 
      "False"
    ], 
    "filename": "scripts/common/dict2model/schemas.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.wotlda.loadout_model.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.game_control.wotlda.loadout_model.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.wotlda.loadout_model.VehicleIdField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_deserialize"
  ], 
  "bases": [
    "dict2model.fields.Integer"
  ]
}

### gui.game_control.wotlda.loadout_model.VehicleIdField._deserialize

- Kind: method
- Signature: (self, incoming, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleIdField", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/loadout_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.wotlda.loadout_model.VehicleLoadout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleLoadout(devices, percentage)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "devices", 
    "percentage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.wotlda.loadout_model.VehicleLoadout._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleLoadout", 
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

### gui.game_control.wotlda.loadout_model.VehicleLoadout._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleLoadout object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleLoadout", 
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

### gui.game_control.wotlda.loadout_model.VehicleLoadout._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleLoadout object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleLoadout", 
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

### gui.game_control.wotlda.loadout_model.VehicleLoadout.devices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleLoadout"
}

### gui.game_control.wotlda.loadout_model.VehicleLoadout.percentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleLoadout"
}

### gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_determineAssistType", 
    "_parse", 
    "convertToView", 
    "gold", 
    "legend", 
    "vehicleId"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel._determineAssistType

- Kind: method
- Signature: (self, vehicleId, linkedVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleId", 
      "linkedVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/loadout_model.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel._parse

- Kind: method
- Signature: (self, loadoutModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadoutModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/loadout_model.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel.convertToView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/loadout_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### gui.game_control.wotlda.loadout_model.baseOptDeviceLoadoutSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutSchema"
}

### gui.game_control.wotlda.loadout_model.vehicleOptDeviceLoadoutsSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsSchema"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel — DECLARES_METHOD → gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel._getDeviceTierArchetype (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel — DECLARES_METHOD → gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel.getDevices (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.EmptyLoadoutField — DECLARES_METHOD → gui.game_control.wotlda.loadout_model.EmptyLoadoutField._convert (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.EmptyLoadoutField — INHERITS → dict2model.fields.UniCapList (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.EquipmentField — INHERITS → gui.game_control.wotlda.loadout_model.NullString (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.List — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.NullString — DECLARES_METHOD → gui.game_control.wotlda.loadout_model.NullString._deserialize (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.NullString — INHERITS → dict2model.fields.String (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.OneOfArchetypes — INHERITS → dict2model.validate.OneOf (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.OptDeviceAssistType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.PercentRange — INHERITS → dict2model.validate.Range (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.PercentageField — DECLARES_METHOD → gui.game_control.wotlda.loadout_model.PercentageField._deserialize (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.PercentageField — INHERITS → dict2model.fields.Float (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.Schema — DECLARES_METHOD → gui.game_control.wotlda.loadout_model.Schema._deserialize (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.Schema — DECLARES_METHOD → gui.game_control.wotlda.loadout_model.Schema._serialize (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.Schema — DECLARES_METHOD → gui.game_control.wotlda.loadout_model.Schema.deserialize (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.Schema — DECLARES_METHOD → gui.game_control.wotlda.loadout_model.Schema.serialize (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.Schema — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.VehicleIdField — DECLARES_METHOD → gui.game_control.wotlda.loadout_model.VehicleIdField._deserialize (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.VehicleIdField — INHERITS → dict2model.fields.Integer (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.VehicleLoadout — DECLARES_METHOD → gui.game_control.wotlda.loadout_model.VehicleLoadout._asdict (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.VehicleLoadout — DECLARES_METHOD → gui.game_control.wotlda.loadout_model.VehicleLoadout._make (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.VehicleLoadout — DECLARES_METHOD → gui.game_control.wotlda.loadout_model.VehicleLoadout._replace (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.VehicleLoadout — DECLARES_PROPERTY → gui.game_control.wotlda.loadout_model.VehicleLoadout.devices (Runtime property descriptor)
- gui.game_control.wotlda.loadout_model.VehicleLoadout — DECLARES_PROPERTY → gui.game_control.wotlda.loadout_model.VehicleLoadout.percentage (Runtime property descriptor)
- gui.game_control.wotlda.loadout_model.VehicleLoadout — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel — DECLARES_METHOD → gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel._determineAssistType (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel — DECLARES_METHOD → gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel._parse (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel — DECLARES_METHOD → gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel.convertToView (Runtime class dictionary)
- gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- gui.game_control.wotlda.loadout_model — EXPOSES_RUNTIME_INSTANCE → gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutSchema (Instance found in module global namespace)
- gui.game_control.wotlda.loadout_model — EXPOSES_RUNTIME_INSTANCE → gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsSchema (Instance found in module global namespace)
- gui.game_control.wotlda.loadout_model — IMPORTS → dict2model.fields (Runtime module namespace reference)
- gui.game_control.wotlda.loadout_model — IMPORTS → dict2model.models (Runtime module namespace reference)
- gui.game_control.wotlda.loadout_model — IMPORTS → dict2model.utils (Runtime module namespace reference)
- gui.game_control.wotlda.loadout_model — IMPORTS → dict2model.validate (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:07Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 41 relationships.
