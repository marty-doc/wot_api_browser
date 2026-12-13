# holiday_ops.helpers.navigation runtime API

- Module: holiday_ops.helpers.navigation
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:22Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### holiday_ops.helpers.navigation

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Event", 
    "HolidayOpsNavigation", 
    "_NavigationState", 
    "absolute_import"
  ]
}

### holiday_ops.helpers.navigation.HolidayOpsNavigation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_navigationState", 
    "clear", 
    "closeMainViewInProcess", 
    "getCurrentMenuName", 
    "getCurrentObject", 
    "getNavigationState", 
    "onVSEObjectChanged", 
    "setCurrentMenuName", 
    "setObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.navigation.HolidayOpsNavigation.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.navigation.HolidayOpsNavigation"
}

### holiday_ops.helpers.navigation.HolidayOpsNavigation.closeMainViewInProcess

- Kind: method
- Signature: (cls, isClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.navigation.HolidayOpsNavigation"
}

### holiday_ops.helpers.navigation.HolidayOpsNavigation.getCurrentMenuName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.navigation.HolidayOpsNavigation"
}

### holiday_ops.helpers.navigation.HolidayOpsNavigation.getCurrentObject

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.navigation.HolidayOpsNavigation"
}

### holiday_ops.helpers.navigation.HolidayOpsNavigation.getNavigationState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.navigation.HolidayOpsNavigation"
}

### holiday_ops.helpers.navigation.HolidayOpsNavigation.setCurrentMenuName

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.navigation.HolidayOpsNavigation"
}

### holiday_ops.helpers.navigation.HolidayOpsNavigation.setObject

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.navigation.HolidayOpsNavigation"
}

### holiday_ops.helpers.navigation._NavigationState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getCurrentMenuName", 
    "getCurrentObject", 
    "isCloseMainViewInProcess", 
    "setCloseMainViewInProcess", 
    "setCurrentMenuName", 
    "setCurrentObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.navigation._NavigationState.getCurrentMenuName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.navigation._NavigationState"
}

### holiday_ops.helpers.navigation._NavigationState.getCurrentObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.navigation._NavigationState"
}

### holiday_ops.helpers.navigation._NavigationState.isCloseMainViewInProcess

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.navigation._NavigationState"
}

### holiday_ops.helpers.navigation._NavigationState.setCloseMainViewInProcess

- Kind: method
- Signature: (self, isClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.navigation._NavigationState"
}

### holiday_ops.helpers.navigation._NavigationState.setCurrentMenuName

- Kind: method
- Signature: (self, currentMenuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.navigation._NavigationState"
}

### holiday_ops.helpers.navigation._NavigationState.setCurrentObject

- Kind: method
- Signature: (self, objectName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.navigation._NavigationState"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.helpers.navigation.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.helpers.navigation.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.helpers.navigation.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.helpers.navigation.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.helpers.navigation.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.helpers.navigation.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.helpers.navigation.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.helpers.navigation.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.helpers.navigation.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.helpers.navigation.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.helpers.navigation.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.helpers.navigation.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.helpers.navigation.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.helpers.navigation.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.helpers.navigation.HolidayOpsNavigation — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.navigation._NavigationState — DECLARES_METHOD → holiday_ops.helpers.navigation._NavigationState.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.helpers.navigation._NavigationState — DECLARES_METHOD → holiday_ops.helpers.navigation._NavigationState.getCurrentObject (Runtime class dictionary)
- holiday_ops.helpers.navigation._NavigationState — DECLARES_METHOD → holiday_ops.helpers.navigation._NavigationState.setCloseMainViewInProcess (Runtime class dictionary)
- holiday_ops.helpers.navigation._NavigationState — DECLARES_METHOD → holiday_ops.helpers.navigation._NavigationState.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.helpers.navigation._NavigationState — DECLARES_METHOD → holiday_ops.helpers.navigation._NavigationState.setCurrentObject (Runtime class dictionary)
- holiday_ops.helpers.navigation._NavigationState — DECLARES_PROPERTY → holiday_ops.helpers.navigation._NavigationState.isCloseMainViewInProcess (Runtime property descriptor)
- holiday_ops.helpers.navigation._NavigationState — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.navigation — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:22Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 16 relationships.
