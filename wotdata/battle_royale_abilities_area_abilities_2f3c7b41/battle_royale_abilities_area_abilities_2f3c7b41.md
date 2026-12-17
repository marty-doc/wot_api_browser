# battle_royale.abilities.area_abilities runtime API

- Module: battle_royale.abilities.area_abilities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:50Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### battle_royale.abilities.area_abilities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AdaptationHealthRestoreEffectArea", 
    "AreaAbilityVisualizationSystem", 
    "AreaAbilityVisualizer", 
    "CGF", 
    "ComponentProperty", 
    "Math", 
    "ThunderStrike", 
    "ZonesCircle", 
    "absolute_import", 
    "registerComponent"
  ]
}

### battle_royale.abilities.area_abilities.AdaptationHealthRestoreEffectArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "teamMateRestoringRadius"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "HealthRestoreActivated", 
    "Reactions", 
    "ThunderStrikeActivated", 
    "TransformAccess", 
    "VisualizerActivated", 
    "ZonesCircleActivated", 
    "_AreaAbilityVisualizationSystem__applyScale", 
    "_AreaAbilityVisualizationSystem__resizeVisualizer", 
    "checkManualRadius", 
    "resizeHealthRestoreAbilityCircle", 
    "resizeThunderTransform", 
    "resizeZonesCircle", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem._AreaAbilityVisualizationSystem__applyScale

- Kind: method
- Signature: (self, transformComponent, radius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transformComponent", 
      "radius"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/area_abilities.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem._AreaAbilityVisualizationSystem__resizeVisualizer

- Kind: method
- Signature: (self, visualizer, radius, transformAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "visualizer", 
      "radius", 
      "transformAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/area_abilities.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.checkManualRadius

- Kind: method
- Signature: (self, visualizer, transformAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "visualizer", 
      "transformAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/area_abilities.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.resizeHealthRestoreAbilityCircle

- Kind: method
- Signature: (self, visualizer, area, transformAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "visualizer", 
      "area", 
      "transformAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/area_abilities.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.resizeThunderTransform

- Kind: method
- Signature: (self, visualizer, thunderStrike, transformAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "visualizer", 
      "thunderStrike", 
      "transformAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/area_abilities.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.resizeZonesCircle

- Kind: method
- Signature: (self, visualizer, zonesCircle, transformAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "visualizer", 
      "zonesCircle", 
      "transformAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/area_abilities.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/area_abilities.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.area_abilities.AreaAbilityVisualizer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "areaTransform", 
    "domain", 
    "editorTitle", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.area_abilities.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.area_abilities.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.area_abilities.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.area_abilities.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.area_abilities.ComponentProperty"
}

### battle_royale.abilities.area_abilities.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.area_abilities.ComponentProperty"
}

### battle_royale.abilities.area_abilities.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.area_abilities.ComponentProperty"
}

### battle_royale.abilities.area_abilities.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.area_abilities.ComponentProperty"
}

### battle_royale.abilities.area_abilities.ThunderStrike

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_prepareDescription", 
    "_readConfig", 
    "applyRadiusVisible", 
    "areaColor", 
    "areaLength", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "battleDescription", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "canBeStoppedRepairKit", 
    "cooldownTime", 
    "damage", 
    "decreaseFactors", 
    "delay", 
    "deployTime", 
    "duration", 
    "isDamageAll", 
    "longDescription", 
    "longFilterAlert", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "noOwner", 
    "shortDescription", 
    "thunderCount", 
    "thunderPeriod", 
    "tooltipIdentifiers"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

### battle_royale.abilities.area_abilities.ThunderStrike._prepareDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.area_abilities.ThunderStrike", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.area_abilities.ThunderStrike._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.area_abilities.ThunderStrike", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.area_abilities.ZonesCircle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDescription", 
    "_readConfig", 
    "influenceZone", 
    "radius", 
    "vehicleHeightMultiplier", 
    "zonesCount"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### battle_royale.abilities.area_abilities.ZonesCircle._getDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.area_abilities.ZonesCircle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.area_abilities.ZonesCircle._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.area_abilities.ZonesCircle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.area_abilities.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- battle_royale.abilities.area_abilities.AdaptationHealthRestoreEffectArea — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem — DECLARES_METHOD → battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem._AreaAbilityVisualizationSystem__applyScale (Runtime class dictionary)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem — DECLARES_METHOD → battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem._AreaAbilityVisualizationSystem__resizeVisualizer (Runtime class dictionary)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem — DECLARES_METHOD → battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.checkManualRadius (Runtime class dictionary)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem — DECLARES_METHOD → battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.resizeHealthRestoreAbilityCircle (Runtime class dictionary)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem — DECLARES_METHOD → battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.resizeThunderTransform (Runtime class dictionary)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem — DECLARES_METHOD → battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.resizeZonesCircle (Runtime class dictionary)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem — DECLARES_METHOD → battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem.update (Runtime class dictionary)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizationSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale.abilities.area_abilities.AreaAbilityVisualizer — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.area_abilities.ComponentProperty — DECLARES_METHOD → battle_royale.abilities.area_abilities.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.abilities.area_abilities.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.area_abilities.ComponentProperty.index (Runtime property descriptor)
- battle_royale.abilities.area_abilities.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.area_abilities.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.abilities.area_abilities.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.area_abilities.ComponentProperty.name (Runtime property descriptor)
- battle_royale.abilities.area_abilities.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.area_abilities.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.abilities.area_abilities.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.area_abilities.ThunderStrike — DECLARES_METHOD → battle_royale.abilities.area_abilities.ThunderStrike._prepareDescription (Runtime class dictionary)
- battle_royale.abilities.area_abilities.ThunderStrike — DECLARES_METHOD → battle_royale.abilities.area_abilities.ThunderStrike._readConfig (Runtime class dictionary)
- battle_royale.abilities.area_abilities.ThunderStrike — INHERITS → battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale.abilities.area_abilities.ThunderStrike — INHERITS → items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- battle_royale.abilities.area_abilities.ThunderStrike — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale.abilities.area_abilities.ThunderStrike — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- battle_royale.abilities.area_abilities.ThunderStrike — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- battle_royale.abilities.area_abilities.ZonesCircle — DECLARES_METHOD → battle_royale.abilities.area_abilities.ZonesCircle._getDescription (Runtime class dictionary)
- battle_royale.abilities.area_abilities.ZonesCircle — DECLARES_METHOD → battle_royale.abilities.area_abilities.ZonesCircle._readConfig (Runtime class dictionary)
- battle_royale.abilities.area_abilities.ZonesCircle — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- battle_royale.abilities.area_abilities — IMPORTS → CGF (Runtime module namespace reference)
- battle_royale.abilities.area_abilities — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:50Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 28 relationships.
