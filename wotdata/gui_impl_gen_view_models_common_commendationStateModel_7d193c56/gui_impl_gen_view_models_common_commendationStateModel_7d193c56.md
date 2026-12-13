# gui.impl.gen.view_models.common.commendationStateModel runtime API

- Module: gui.impl.gen.view_models.common.commendationStateModel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:42Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.common.commendationStateModel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CommendationStateEnum", 
    "CommendationStateModel", 
    "Enum", 
    "ViewModel"
  ]
}

### gui.impl.gen.view_models.common.commendationStateModel.CommendationStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "COMMENDBACK", 
    "COMMENDFIRST", 
    "MUTUALCOMMENDATION", 
    "OUTGOINGCOMMENDATION", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getCommendationState", 
    "getIsNewState", 
    "setCommendationState", 
    "setIsNewState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel.getCommendationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel.getIsNewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel.setCommendationState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel.setIsNewState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.gen.view_models.common.commendationStateModel.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.Enum"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

### gui.impl.gen.view_models.common.commendationStateModel.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.commendationStateModel.ViewModel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.gen.view_models.common.commendationStateModel.CommendationStateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel.getCommendationState (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel.getIsNewState (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel.setCommendationState (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel.setIsNewState (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.CommendationStateModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.common.commendationStateModel.Enum — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getArray (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getBool (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getMap (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getReal (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getResource (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getString (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getValue (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getView (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setArray (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setBool (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setMap (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setReal (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setResource (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setString (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setValue (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setView (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel.commit (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel.hold (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel.rollback (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.common.commendationStateModel.ViewModel.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.common.commendationStateModel.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:42Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 47 relationships.
