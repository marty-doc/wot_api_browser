# armor_flashlight runtime API

- Module: armor_flashlight
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:34Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### armor_flashlight

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "ArmorFlashlightSingleton"
  ]
}

### armor_flashlight.ArmorFlashlightSingleton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "resetTargetTank", 
    "setSettings", 
    "setShotParams", 
    "setTankData", 
    "setTargetTank", 
    "setVisible"
  ], 
  "bases": [
    "CGF.ISingleton"
  ]
}

### armor_flashlight.ArmorFlashlightSingleton.resetTargetTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resetTargetTank(self: armor_flashlight.ArmorFlashlightSingleton) -> None


Attributes JSON:
{
  "owner_class": "armor_flashlight.ArmorFlashlightSingleton", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "resetTargetTank(self: armor_flashlight.ArmorFlashlightSingleton) -> None\n", 
    "kind": "native_callable"
  }
}

### armor_flashlight.ArmorFlashlightSingleton.setSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setSettings(self: armor_flashlight.ArmorFlashlightSingleton, arg0: float, arg1: List[Vector4], arg2: unicode, arg3: float, arg4: List[Tuple[float, float]], arg5: List[Tuple[float, float]], arg6: List[Tuple[float, float]], arg7: float, arg8: float, arg9: float, arg10: float, arg11: float, arg12: float) -> None


Attributes JSON:
{
  "owner_class": "armor_flashlight.ArmorFlashlightSingleton", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setSettings(self: armor_flashlight.ArmorFlashlightSingleton, arg0: float, arg1: List[Vector4], arg2: unicode, arg3: float, arg4: List[Tuple[float, float]], arg5: List[Tuple[float, float]], arg6: List[Tuple[float, float]], arg7: float, arg8: float, arg9: float, arg10: float, arg11: float, arg12: float) -> None\n", 
    "kind": "native_callable"
  }
}

### armor_flashlight.ArmorFlashlightSingleton.setShotParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setShotParams(self: armor_flashlight.ArmorFlashlightSingleton, arg0: float, arg1: float, arg2: float, arg3: int, arg4: float, arg5: float, arg6: float, arg7: float, arg8: Math.MatrixProvider, arg9: Vector3, arg10: Vector3, arg11: float, arg12: float, arg13: float, arg14: bool, arg15: float, arg16: float) -> None


Attributes JSON:
{
  "owner_class": "armor_flashlight.ArmorFlashlightSingleton", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setShotParams(self: armor_flashlight.ArmorFlashlightSingleton, arg0: float, arg1: float, arg2: float, arg3: int, arg4: float, arg5: float, arg6: float, arg7: float, arg8: Math.MatrixProvider, arg9: Vector3, arg10: Vector3, arg11: float, arg12: float, arg13: float, arg14: bool, arg15: float, arg16: float) -> None\n", 
    "kind": "native_callable"
  }
}

### armor_flashlight.ArmorFlashlightSingleton.setTankData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTankData(self: armor_flashlight.ArmorFlashlightSingleton, arg0: int, arg1: Dict[unicode, List[TankMaterialInfo]], arg2: BW::ScriptObject, arg3: cgf::GameObject) -> None


Attributes JSON:
{
  "owner_class": "armor_flashlight.ArmorFlashlightSingleton", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTankData(self: armor_flashlight.ArmorFlashlightSingleton, arg0: int, arg1: Dict[unicode, List[TankMaterialInfo]], arg2: BW::ScriptObject, arg3: cgf::GameObject) -> None\n", 
    "kind": "native_callable"
  }
}

### armor_flashlight.ArmorFlashlightSingleton.setTargetTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTargetTank(self: armor_flashlight.ArmorFlashlightSingleton, arg0: int, arg1: Compound.CompoundModel, arg2: cgf::GameObject, arg3: bool) -> None


Attributes JSON:
{
  "owner_class": "armor_flashlight.ArmorFlashlightSingleton", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTargetTank(self: armor_flashlight.ArmorFlashlightSingleton, arg0: int, arg1: Compound.CompoundModel, arg2: cgf::GameObject, arg3: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### armor_flashlight.ArmorFlashlightSingleton.setVisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVisible(self: armor_flashlight.ArmorFlashlightSingleton, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "armor_flashlight.ArmorFlashlightSingleton", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVisible(self: armor_flashlight.ArmorFlashlightSingleton, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- armor_flashlight.ArmorFlashlightSingleton — DECLARES_METHOD → armor_flashlight.ArmorFlashlightSingleton.resetTargetTank (Runtime class dictionary)
- armor_flashlight.ArmorFlashlightSingleton — DECLARES_METHOD → armor_flashlight.ArmorFlashlightSingleton.setSettings (Runtime class dictionary)
- armor_flashlight.ArmorFlashlightSingleton — DECLARES_METHOD → armor_flashlight.ArmorFlashlightSingleton.setShotParams (Runtime class dictionary)
- armor_flashlight.ArmorFlashlightSingleton — DECLARES_METHOD → armor_flashlight.ArmorFlashlightSingleton.setTankData (Runtime class dictionary)
- armor_flashlight.ArmorFlashlightSingleton — DECLARES_METHOD → armor_flashlight.ArmorFlashlightSingleton.setTargetTank (Runtime class dictionary)
- armor_flashlight.ArmorFlashlightSingleton — DECLARES_METHOD → armor_flashlight.ArmorFlashlightSingleton.setVisible (Runtime class dictionary)
- armor_flashlight.ArmorFlashlightSingleton — INHERITS → CGF.ISingleton (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:34Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
