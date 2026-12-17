# armor_inspector runtime API

- Module: armor_inspector
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:35Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### armor_inspector

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FADE_DURATION", 
    "getColor", 
    "getPenColor", 
    "hide", 
    "setSettings", 
    "setShellParams", 
    "show"
  ]
}

### armor_inspector.FADE_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### armor_inspector.getColor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getColor(arg0: float, arg1: bool) -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getColor(arg0: float, arg1: bool) -> int\n", 
    "kind": "native_callable"
  }
}

### armor_inspector.getPenColor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getPenColor(arg0: float) -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getPenColor(arg0: float) -> int\n", 
    "kind": "native_callable"
  }
}

### armor_inspector.hide

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

hide(spaceID: int, tankID: int, withFade: bool = False) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "hide(spaceID: int, tankID: int, withFade: bool = False) -> None\n", 
    "kind": "native_callable"
  }
}

### armor_inspector.setSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setSettings(arg0: int, arg1: float, arg2: unicode, arg3: unicode, arg4: unicode, arg5: unicode, arg6: unicode) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setSettings(arg0: int, arg1: float, arg2: unicode, arg3: unicode, arg4: unicode, arg5: unicode, arg6: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### armor_inspector.setShellParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setShellParams(spaceID: int, shellCaliber: float, shellPiercingFull: float, shellPiercingMin: float, shellPiercingMax: float, normalizationAngle: float, ricochetAngleCos: float, shellJetLossPPByDist: float, shellMayRicochet: bool, shellCheckCaliberForRicochet: bool, shieldPenetration: float, shellTypeMaxDamage: float, useHEShell: bool) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setShellParams(spaceID: int, shellCaliber: float, shellPiercingFull: float, shellPiercingMin: float, shellPiercingMax: float, normalizationAngle: float, ricochetAngleCos: float, shellJetLossPPByDist: float, shellMayRicochet: bool, shellCheckCaliberForRicochet: bool, shieldPenetration: float, shellTypeMaxDamage: float, useHEShell: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### armor_inspector.show

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

show(spaceID: int, tankID: int, gameObject: cgf::GameObject, tankMaterialInfos: Dict[int, List[TankMaterialInfo]], normal: ArmorInfo, spaced: ArmorInfo, showProbability: bool, withFade: bool = False) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "show(spaceID: int, tankID: int, gameObject: cgf::GameObject, tankMaterialInfos: Dict[int, List[TankMaterialInfo]], normal: ArmorInfo, spaced: ArmorInfo, showProbability: bool, withFade: bool = False) -> bool\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:35Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 0 relationships.
