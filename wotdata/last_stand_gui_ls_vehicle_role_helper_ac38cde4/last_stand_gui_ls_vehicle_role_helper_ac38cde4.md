# last_stand.gui.ls_vehicle_role_helper runtime API

- Module: last_stand.gui.ls_vehicle_role_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:22Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### last_stand.gui.ls_vehicle_role_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ENEMY_ROLE_TAG_PREFIX", 
    "LSVehicleRoleHelper", 
    "_LSROLE_PREFIX_LEN", 
    "absolute_import", 
    "g_vehicleRoleHelper", 
    "getVehicleRole"
  ]
}

### last_stand.gui.ls_vehicle_role_helper.ENEMY_ROLE_TAG_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LSVehicleRoleHelper__extractVehicleRole", 
    "_LSVehicleRoleHelper__getReturnValue", 
    "getVehicleRole"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper._LSVehicleRoleHelper__extractVehicleRole

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper"
}

### last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper._LSVehicleRoleHelper__getReturnValue

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper"
}

### last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper.getVehicleRole

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper"
}

### last_stand.gui.ls_vehicle_role_helper._LSROLE_PREFIX_LEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.ls_vehicle_role_helper.g_vehicleRoleHelper

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_LSVehicleRoleHelper__vehicleRoles", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper"
}

### last_stand.gui.ls_vehicle_role_helper.getVehicleRole

- Kind: function
- Signature: (vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper — DECLARES_METHOD → last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper._LSVehicleRoleHelper__extractVehicleRole (Runtime class dictionary)
- last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper — DECLARES_METHOD → last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper._LSVehicleRoleHelper__getReturnValue (Runtime class dictionary)
- last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper — DECLARES_METHOD → last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper.getVehicleRole (Runtime class dictionary)
- last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.ls_vehicle_role_helper — EXPOSES_RUNTIME_INSTANCE → last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:22Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 5 relationships.
