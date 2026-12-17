# items.components.chassis_components runtime API

- Module: items.components.chassis_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:57Z
- Symbols: 168
- Resources: 0

## Runtime symbols

### items.components.chassis_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "GroundNode", 
    "GroundNodeGroup", 
    "LeveredSuspensionConfig", 
    "ReflectionMetaclass", 
    "SplineConfig", 
    "SplineSegmentModelSet", 
    "SplineTrackPairDesc", 
    "SuspensionLever", 
    "Traces", 
    "TrackBasicVisualParams", 
    "TrackDebrisParams", 
    "TrackNode", 
    "TrackPair", 
    "TrackPairDebris", 
    "TrackPairParams", 
    "TrackSplineParams", 
    "Wheel", 
    "WheelGroup", 
    "WheelsConfig", 
    "absolute_import", 
    "namedtuple", 
    "path_builder", 
    "reflectedNamedTuple", 
    "viewitems", 
    "with_metaclass"
  ]
}

### items.components.chassis_components.GroundNode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GroundNode(nodeName, affectedWheelName, isLeft, minOffset, maxOffset, collisionSamplesCount, hasLiftMode)

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "affectedWheelName", 
    "collisionSamplesCount", 
    "hasLiftMode", 
    "isLeft", 
    "maxOffset", 
    "minOffset", 
    "nodeName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.GroundNode._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.GroundNode", 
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

### items.components.chassis_components.GroundNode._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GroundNode object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.GroundNode", 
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

### items.components.chassis_components.GroundNode._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GroundNode object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.GroundNode", 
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

### items.components.chassis_components.GroundNode.affectedWheelName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNode"
}

### items.components.chassis_components.GroundNode.collisionSamplesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNode"
}

### items.components.chassis_components.GroundNode.hasLiftMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNode"
}

### items.components.chassis_components.GroundNode.isLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNode"
}

### items.components.chassis_components.GroundNode.maxOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNode"
}

### items.components.chassis_components.GroundNode.minOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNode"
}

### items.components.chassis_components.GroundNode.nodeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNode"
}

### items.components.chassis_components.GroundNodeGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GroundNodeGroup(isLeft, minOffset, maxOffset, nodesTemplate, affectedWheelsTemplate, nodesCount, startIndex, collisionSamplesCount, hasLiftMode)

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "affectedWheelsTemplate", 
    "collisionSamplesCount", 
    "hasLiftMode", 
    "isLeft", 
    "maxOffset", 
    "minOffset", 
    "nodesCount", 
    "nodesTemplate", 
    "startIndex"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.GroundNodeGroup._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.GroundNodeGroup", 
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

### items.components.chassis_components.GroundNodeGroup._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GroundNodeGroup object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.GroundNodeGroup", 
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

### items.components.chassis_components.GroundNodeGroup._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GroundNodeGroup object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.GroundNodeGroup", 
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

### items.components.chassis_components.GroundNodeGroup.affectedWheelsTemplate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

### items.components.chassis_components.GroundNodeGroup.collisionSamplesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

### items.components.chassis_components.GroundNodeGroup.hasLiftMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

### items.components.chassis_components.GroundNodeGroup.isLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

### items.components.chassis_components.GroundNodeGroup.maxOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

### items.components.chassis_components.GroundNodeGroup.minOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

### items.components.chassis_components.GroundNodeGroup.nodesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

### items.components.chassis_components.GroundNodeGroup.nodesTemplate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

### items.components.chassis_components.GroundNodeGroup.startIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

### items.components.chassis_components.LeveredSuspensionConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

LeveredSuspensionConfig(levers, interpolationSpeedMul, lodSettings, activePostmortem)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "activePostmortem", 
    "interpolationSpeedMul", 
    "levers", 
    "lodSettings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.LeveredSuspensionConfig._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.LeveredSuspensionConfig", 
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

### items.components.chassis_components.LeveredSuspensionConfig._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new LeveredSuspensionConfig object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.LeveredSuspensionConfig", 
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

### items.components.chassis_components.LeveredSuspensionConfig._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new LeveredSuspensionConfig object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.LeveredSuspensionConfig", 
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

### items.components.chassis_components.LeveredSuspensionConfig.activePostmortem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.LeveredSuspensionConfig"
}

### items.components.chassis_components.LeveredSuspensionConfig.interpolationSpeedMul

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.LeveredSuspensionConfig"
}

### items.components.chassis_components.LeveredSuspensionConfig.levers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.LeveredSuspensionConfig"
}

### items.components.chassis_components.LeveredSuspensionConfig.lodSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.LeveredSuspensionConfig"
}

### items.components.chassis_components.ReflectionMetaclass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.chassis_components.SplineConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SplineConfig(trackPairs, lodDist)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "lodDist", 
    "trackPairs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.SplineConfig._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.SplineConfig", 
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

### items.components.chassis_components.SplineConfig._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SplineConfig object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.SplineConfig", 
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

### items.components.chassis_components.SplineConfig._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SplineConfig object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.SplineConfig", 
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

### items.components.chassis_components.SplineConfig.lodDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SplineConfig"
}

### items.components.chassis_components.SplineConfig.trackPairs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SplineConfig"
}

### items.components.chassis_components.SplineSegmentModelSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SplineSegmentModelSet(left, right, secondLeft, secondRight)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "left", 
    "right", 
    "secondLeft", 
    "secondRight"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.SplineSegmentModelSet._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.SplineSegmentModelSet", 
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

### items.components.chassis_components.SplineSegmentModelSet._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SplineSegmentModelSet object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.SplineSegmentModelSet", 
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

### items.components.chassis_components.SplineSegmentModelSet._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SplineSegmentModelSet object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.SplineSegmentModelSet", 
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

### items.components.chassis_components.SplineSegmentModelSet.left

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SplineSegmentModelSet"
}

### items.components.chassis_components.SplineSegmentModelSet.right

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SplineSegmentModelSet"
}

### items.components.chassis_components.SplineSegmentModelSet.secondLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SplineSegmentModelSet"
}

### items.components.chassis_components.SplineSegmentModelSet.secondRight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SplineSegmentModelSet"
}

### items.components.chassis_components.SplineTrackPairDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_getModelSet", 
    "atlasUTiles", 
    "atlasVTiles", 
    "leftDesc", 
    "prerequisites", 
    "rightDesc", 
    "segment2ModelLeft", 
    "segment2ModelRight", 
    "segment2Offset", 
    "segmentLength", 
    "segmentModelLeft", 
    "segmentModelRight", 
    "segmentModelSets", 
    "segmentOffset", 
    "trackPairIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.chassis_components.SplineTrackPairDesc._getModelSet

- Kind: method
- Signature: (self, modelSetName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.SplineTrackPairDesc", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelSetName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/chassis_components.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.chassis_components.SplineTrackPairDesc.prerequisites

- Kind: method
- Signature: (self, modelSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.SplineTrackPairDesc", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelSet"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/chassis_components.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.chassis_components.SplineTrackPairDesc.segment2ModelLeft

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.SplineTrackPairDesc", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelSetName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/chassis_components.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.chassis_components.SplineTrackPairDesc.segment2ModelRight

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.SplineTrackPairDesc", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelSetName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/chassis_components.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.chassis_components.SplineTrackPairDesc.segmentModelLeft

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.SplineTrackPairDesc", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelSetName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/chassis_components.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.chassis_components.SplineTrackPairDesc.segmentModelRight

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.SplineTrackPairDesc", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelSetName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/chassis_components.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.chassis_components.SuspensionLever

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SuspensionLever(startNodeName, jointNodeName, trackNodeName, minAngle, maxAngle, collisionSamplesCount, hasLiftMode, affectedWheelName)

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "affectedWheelName", 
    "collisionSamplesCount", 
    "hasLiftMode", 
    "jointNodeName", 
    "maxAngle", 
    "minAngle", 
    "startNodeName", 
    "trackNodeName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.SuspensionLever._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.SuspensionLever", 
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

### items.components.chassis_components.SuspensionLever._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SuspensionLever object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.SuspensionLever", 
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

### items.components.chassis_components.SuspensionLever._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SuspensionLever object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.SuspensionLever", 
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

### items.components.chassis_components.SuspensionLever.affectedWheelName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

### items.components.chassis_components.SuspensionLever.collisionSamplesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

### items.components.chassis_components.SuspensionLever.hasLiftMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

### items.components.chassis_components.SuspensionLever.jointNodeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

### items.components.chassis_components.SuspensionLever.maxAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

### items.components.chassis_components.SuspensionLever.minAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

### items.components.chassis_components.SuspensionLever.startNodeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

### items.components.chassis_components.SuspensionLever.trackNodeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

### items.components.chassis_components.Traces

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Traces(lodDist, bufferPrefs, textureSet, centerOffset, size, activePostmortem)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "activePostmortem", 
    "bufferPrefs", 
    "centerOffset", 
    "lodDist", 
    "size", 
    "textureSet"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.Traces._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.Traces", 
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

### items.components.chassis_components.Traces._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Traces object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.Traces", 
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

### items.components.chassis_components.Traces._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Traces object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.Traces", 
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

### items.components.chassis_components.Traces.activePostmortem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Traces"
}

### items.components.chassis_components.Traces.bufferPrefs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Traces"
}

### items.components.chassis_components.Traces.centerOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Traces"
}

### items.components.chassis_components.Traces.lodDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Traces"
}

### items.components.chassis_components.Traces.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Traces"
}

### items.components.chassis_components.Traces.textureSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Traces"
}

### items.components.chassis_components.TrackBasicVisualParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TrackBasicVisualParams(lodDist, trackPairs)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "lodDist", 
    "trackPairs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.TrackBasicVisualParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackBasicVisualParams", 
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

### items.components.chassis_components.TrackBasicVisualParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TrackBasicVisualParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackBasicVisualParams", 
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

### items.components.chassis_components.TrackBasicVisualParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TrackBasicVisualParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackBasicVisualParams", 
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

### items.components.chassis_components.TrackBasicVisualParams.lodDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackBasicVisualParams"
}

### items.components.chassis_components.TrackBasicVisualParams.trackPairs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackBasicVisualParams"
}

### items.components.chassis_components.TrackDebrisParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TrackDebrisParams(destructionEffect, physicalParams, destructionEffectData, nodesRemap)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "destructionEffect", 
    "destructionEffectData", 
    "nodesRemap", 
    "physicalParams"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.TrackDebrisParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackDebrisParams", 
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

### items.components.chassis_components.TrackDebrisParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TrackDebrisParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackDebrisParams", 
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

### items.components.chassis_components.TrackDebrisParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TrackDebrisParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackDebrisParams", 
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

### items.components.chassis_components.TrackDebrisParams.destructionEffect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackDebrisParams"
}

### items.components.chassis_components.TrackDebrisParams.destructionEffectData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackDebrisParams"
}

### items.components.chassis_components.TrackDebrisParams.nodesRemap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackDebrisParams"
}

### items.components.chassis_components.TrackDebrisParams.physicalParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackDebrisParams"
}

### items.components.chassis_components.TrackNode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TrackNode(name, isLeft, initialOffset, leftNodeName, rightNodeName, damping, elasticity, forwardElasticityCoeff, backwardElasticityCoeff)

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "backwardElasticityCoeff", 
    "damping", 
    "elasticity", 
    "forwardElasticityCoeff", 
    "initialOffset", 
    "isLeft", 
    "leftNodeName", 
    "name", 
    "rightNodeName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.TrackNode._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackNode", 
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

### items.components.chassis_components.TrackNode._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TrackNode object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackNode", 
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

### items.components.chassis_components.TrackNode._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TrackNode object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackNode", 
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

### items.components.chassis_components.TrackNode.backwardElasticityCoeff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

### items.components.chassis_components.TrackNode.damping

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

### items.components.chassis_components.TrackNode.elasticity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

### items.components.chassis_components.TrackNode.forwardElasticityCoeff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

### items.components.chassis_components.TrackNode.initialOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

### items.components.chassis_components.TrackNode.isLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

### items.components.chassis_components.TrackNode.leftNodeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

### items.components.chassis_components.TrackNode.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

### items.components.chassis_components.TrackNode.rightNodeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

### items.components.chassis_components.TrackPair

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TrackPair(hitTesterManager, materials, healthParams, breakMode)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "breakMode", 
    "healthParams", 
    "hitTester", 
    "hitTesterManager", 
    "materials"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.TrackPair._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackPair", 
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

### items.components.chassis_components.TrackPair._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TrackPair object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackPair", 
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

### items.components.chassis_components.TrackPair._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TrackPair object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackPair", 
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

### items.components.chassis_components.TrackPair.breakMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPair"
}

### items.components.chassis_components.TrackPair.healthParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPair"
}

### items.components.chassis_components.TrackPair.hitTester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPair"
}

### items.components.chassis_components.TrackPair.hitTesterManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPair"
}

### items.components.chassis_components.TrackPair.materials

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPair"
}

### items.components.chassis_components.TrackPairDebris

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TrackPairDebris(left, right)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "left", 
    "right"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.TrackPairDebris._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackPairDebris", 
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

### items.components.chassis_components.TrackPairDebris._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TrackPairDebris object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackPairDebris", 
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

### items.components.chassis_components.TrackPairDebris._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TrackPairDebris object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackPairDebris", 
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

### items.components.chassis_components.TrackPairDebris.left

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPairDebris"
}

### items.components.chassis_components.TrackPairDebris.right

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPairDebris"
}

### items.components.chassis_components.TrackPairParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TrackPairParams(leftMaterial, rightMaterial, textureScale, tracksDebris)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "leftMaterial", 
    "rightMaterial", 
    "textureScale", 
    "tracksDebris"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.TrackPairParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackPairParams", 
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

### items.components.chassis_components.TrackPairParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TrackPairParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackPairParams", 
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

### items.components.chassis_components.TrackPairParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TrackPairParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackPairParams", 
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

### items.components.chassis_components.TrackPairParams.leftMaterial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPairParams"
}

### items.components.chassis_components.TrackPairParams.rightMaterial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPairParams"
}

### items.components.chassis_components.TrackPairParams.textureScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPairParams"
}

### items.components.chassis_components.TrackPairParams.tracksDebris

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPairParams"
}

### items.components.chassis_components.TrackSplineParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TrackSplineParams(thickness, maxAmplitude, maxOffset, gravity)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "gravity", 
    "maxAmplitude", 
    "maxOffset", 
    "thickness"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.TrackSplineParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackSplineParams", 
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

### items.components.chassis_components.TrackSplineParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TrackSplineParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackSplineParams", 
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

### items.components.chassis_components.TrackSplineParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TrackSplineParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.TrackSplineParams", 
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

### items.components.chassis_components.TrackSplineParams.gravity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackSplineParams"
}

### items.components.chassis_components.TrackSplineParams.maxAmplitude

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackSplineParams"
}

### items.components.chassis_components.TrackSplineParams.maxOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackSplineParams"
}

### items.components.chassis_components.TrackSplineParams.thickness

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackSplineParams"
}

### items.components.chassis_components.Wheel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Wheel(index, isLeft, radius, nodeName, isLeading, leadingSyncAngle, hitTesterManager, materials, position)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "hitTester", 
    "hitTesterManager", 
    "index", 
    "isLeading", 
    "isLeft", 
    "leadingSyncAngle", 
    "materials", 
    "nodeName", 
    "position", 
    "radius"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.Wheel._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.Wheel", 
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

### items.components.chassis_components.Wheel._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Wheel object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.Wheel", 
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

### items.components.chassis_components.Wheel._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Wheel object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.Wheel", 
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

### items.components.chassis_components.Wheel.hitTester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

### items.components.chassis_components.Wheel.hitTesterManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

### items.components.chassis_components.Wheel.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

### items.components.chassis_components.Wheel.isLeading

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

### items.components.chassis_components.Wheel.isLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

### items.components.chassis_components.Wheel.leadingSyncAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

### items.components.chassis_components.Wheel.materials

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

### items.components.chassis_components.Wheel.nodeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

### items.components.chassis_components.Wheel.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

### items.components.chassis_components.Wheel.radius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

### items.components.chassis_components.WheelGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

WheelGroup(isLeft, template, count, startIndex, radius)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "isLeft", 
    "radius", 
    "startIndex", 
    "template"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.WheelGroup._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.WheelGroup", 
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

### items.components.chassis_components.WheelGroup._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new WheelGroup object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.WheelGroup", 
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

### items.components.chassis_components.WheelGroup._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new WheelGroup object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.WheelGroup", 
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

### items.components.chassis_components.WheelGroup.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.WheelGroup"
}

### items.components.chassis_components.WheelGroup.isLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.WheelGroup"
}

### items.components.chassis_components.WheelGroup.radius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.WheelGroup"
}

### items.components.chassis_components.WheelGroup.startIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.WheelGroup"
}

### items.components.chassis_components.WheelGroup.template

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.WheelGroup"
}

### items.components.chassis_components.WheelsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

WheelsConfig(groups, wheels)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "groups", 
    "wheels"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.WheelsConfig._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.WheelsConfig", 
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

### items.components.chassis_components.WheelsConfig._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new WheelsConfig object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.WheelsConfig", 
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

### items.components.chassis_components.WheelsConfig._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new WheelsConfig object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.chassis_components.WheelsConfig", 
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

### items.components.chassis_components.WheelsConfig.groups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.WheelsConfig"
}

### items.components.chassis_components.WheelsConfig.wheels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.WheelsConfig"
}

### items.components.chassis_components.namedtuple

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

### items.components.chassis_components.reflectedNamedTuple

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

### items.components.chassis_components.viewitems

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

### items.components.chassis_components.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "meta"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/patched_future.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.chassis_components.GroundNodeGroup — DECLARES_METHOD → items.components.chassis_components.GroundNodeGroup._asdict (Runtime class dictionary)
- items.components.chassis_components.GroundNodeGroup — DECLARES_METHOD → items.components.chassis_components.GroundNodeGroup._make (Runtime class dictionary)
- items.components.chassis_components.GroundNodeGroup — DECLARES_METHOD → items.components.chassis_components.GroundNodeGroup._replace (Runtime class dictionary)
- items.components.chassis_components.GroundNodeGroup — DECLARES_PROPERTY → items.components.chassis_components.GroundNodeGroup.affectedWheelsTemplate (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup — DECLARES_PROPERTY → items.components.chassis_components.GroundNodeGroup.collisionSamplesCount (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup — DECLARES_PROPERTY → items.components.chassis_components.GroundNodeGroup.hasLiftMode (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup — DECLARES_PROPERTY → items.components.chassis_components.GroundNodeGroup.isLeft (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup — DECLARES_PROPERTY → items.components.chassis_components.GroundNodeGroup.maxOffset (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup — DECLARES_PROPERTY → items.components.chassis_components.GroundNodeGroup.minOffset (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup — DECLARES_PROPERTY → items.components.chassis_components.GroundNodeGroup.nodesCount (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup — DECLARES_PROPERTY → items.components.chassis_components.GroundNodeGroup.nodesTemplate (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup — DECLARES_PROPERTY → items.components.chassis_components.GroundNodeGroup.startIndex (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.GroundNode — DECLARES_METHOD → items.components.chassis_components.GroundNode._asdict (Runtime class dictionary)
- items.components.chassis_components.GroundNode — DECLARES_METHOD → items.components.chassis_components.GroundNode._make (Runtime class dictionary)
- items.components.chassis_components.GroundNode — DECLARES_METHOD → items.components.chassis_components.GroundNode._replace (Runtime class dictionary)
- items.components.chassis_components.GroundNode — DECLARES_PROPERTY → items.components.chassis_components.GroundNode.affectedWheelName (Runtime property descriptor)
- items.components.chassis_components.GroundNode — DECLARES_PROPERTY → items.components.chassis_components.GroundNode.collisionSamplesCount (Runtime property descriptor)
- items.components.chassis_components.GroundNode — DECLARES_PROPERTY → items.components.chassis_components.GroundNode.hasLiftMode (Runtime property descriptor)
- items.components.chassis_components.GroundNode — DECLARES_PROPERTY → items.components.chassis_components.GroundNode.isLeft (Runtime property descriptor)
- items.components.chassis_components.GroundNode — DECLARES_PROPERTY → items.components.chassis_components.GroundNode.maxOffset (Runtime property descriptor)
- items.components.chassis_components.GroundNode — DECLARES_PROPERTY → items.components.chassis_components.GroundNode.minOffset (Runtime property descriptor)
- items.components.chassis_components.GroundNode — DECLARES_PROPERTY → items.components.chassis_components.GroundNode.nodeName (Runtime property descriptor)
- items.components.chassis_components.GroundNode — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.LeveredSuspensionConfig — DECLARES_METHOD → items.components.chassis_components.LeveredSuspensionConfig._asdict (Runtime class dictionary)
- items.components.chassis_components.LeveredSuspensionConfig — DECLARES_METHOD → items.components.chassis_components.LeveredSuspensionConfig._make (Runtime class dictionary)
- items.components.chassis_components.LeveredSuspensionConfig — DECLARES_METHOD → items.components.chassis_components.LeveredSuspensionConfig._replace (Runtime class dictionary)
- items.components.chassis_components.LeveredSuspensionConfig — DECLARES_PROPERTY → items.components.chassis_components.LeveredSuspensionConfig.activePostmortem (Runtime property descriptor)
- items.components.chassis_components.LeveredSuspensionConfig — DECLARES_PROPERTY → items.components.chassis_components.LeveredSuspensionConfig.interpolationSpeedMul (Runtime property descriptor)
- items.components.chassis_components.LeveredSuspensionConfig — DECLARES_PROPERTY → items.components.chassis_components.LeveredSuspensionConfig.levers (Runtime property descriptor)
- items.components.chassis_components.LeveredSuspensionConfig — DECLARES_PROPERTY → items.components.chassis_components.LeveredSuspensionConfig.lodSettings (Runtime property descriptor)
- items.components.chassis_components.LeveredSuspensionConfig — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.ReflectionMetaclass — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.chassis_components.SplineConfig — DECLARES_METHOD → items.components.chassis_components.SplineConfig._asdict (Runtime class dictionary)
- items.components.chassis_components.SplineConfig — DECLARES_METHOD → items.components.chassis_components.SplineConfig._make (Runtime class dictionary)
- items.components.chassis_components.SplineConfig — DECLARES_METHOD → items.components.chassis_components.SplineConfig._replace (Runtime class dictionary)
- items.components.chassis_components.SplineConfig — DECLARES_PROPERTY → items.components.chassis_components.SplineConfig.lodDist (Runtime property descriptor)
- items.components.chassis_components.SplineConfig — DECLARES_PROPERTY → items.components.chassis_components.SplineConfig.trackPairs (Runtime property descriptor)
- items.components.chassis_components.SplineConfig — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.SplineSegmentModelSet — DECLARES_METHOD → items.components.chassis_components.SplineSegmentModelSet._asdict (Runtime class dictionary)
- items.components.chassis_components.SplineSegmentModelSet — DECLARES_METHOD → items.components.chassis_components.SplineSegmentModelSet._make (Runtime class dictionary)
- items.components.chassis_components.SplineSegmentModelSet — DECLARES_METHOD → items.components.chassis_components.SplineSegmentModelSet._replace (Runtime class dictionary)
- items.components.chassis_components.SplineSegmentModelSet — DECLARES_PROPERTY → items.components.chassis_components.SplineSegmentModelSet.left (Runtime property descriptor)
- items.components.chassis_components.SplineSegmentModelSet — DECLARES_PROPERTY → items.components.chassis_components.SplineSegmentModelSet.right (Runtime property descriptor)
- items.components.chassis_components.SplineSegmentModelSet — DECLARES_PROPERTY → items.components.chassis_components.SplineSegmentModelSet.secondLeft (Runtime property descriptor)
- items.components.chassis_components.SplineSegmentModelSet — DECLARES_PROPERTY → items.components.chassis_components.SplineSegmentModelSet.secondRight (Runtime property descriptor)
- items.components.chassis_components.SplineSegmentModelSet — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.SplineTrackPairDesc — DECLARES_METHOD → items.components.chassis_components.SplineTrackPairDesc._getModelSet (Runtime class dictionary)
- items.components.chassis_components.SplineTrackPairDesc — DECLARES_METHOD → items.components.chassis_components.SplineTrackPairDesc.prerequisites (Runtime class dictionary)
- items.components.chassis_components.SplineTrackPairDesc — DECLARES_METHOD → items.components.chassis_components.SplineTrackPairDesc.segment2ModelLeft (Runtime class dictionary)
- items.components.chassis_components.SplineTrackPairDesc — DECLARES_METHOD → items.components.chassis_components.SplineTrackPairDesc.segment2ModelRight (Runtime class dictionary)
- items.components.chassis_components.SplineTrackPairDesc — DECLARES_METHOD → items.components.chassis_components.SplineTrackPairDesc.segmentModelLeft (Runtime class dictionary)
- items.components.chassis_components.SplineTrackPairDesc — DECLARES_METHOD → items.components.chassis_components.SplineTrackPairDesc.segmentModelRight (Runtime class dictionary)
- items.components.chassis_components.SplineTrackPairDesc — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.chassis_components.SuspensionLever — DECLARES_METHOD → items.components.chassis_components.SuspensionLever._asdict (Runtime class dictionary)
- items.components.chassis_components.SuspensionLever — DECLARES_METHOD → items.components.chassis_components.SuspensionLever._make (Runtime class dictionary)
- items.components.chassis_components.SuspensionLever — DECLARES_METHOD → items.components.chassis_components.SuspensionLever._replace (Runtime class dictionary)
- items.components.chassis_components.SuspensionLever — DECLARES_PROPERTY → items.components.chassis_components.SuspensionLever.affectedWheelName (Runtime property descriptor)
- items.components.chassis_components.SuspensionLever — DECLARES_PROPERTY → items.components.chassis_components.SuspensionLever.collisionSamplesCount (Runtime property descriptor)
- items.components.chassis_components.SuspensionLever — DECLARES_PROPERTY → items.components.chassis_components.SuspensionLever.hasLiftMode (Runtime property descriptor)
- items.components.chassis_components.SuspensionLever — DECLARES_PROPERTY → items.components.chassis_components.SuspensionLever.jointNodeName (Runtime property descriptor)
- items.components.chassis_components.SuspensionLever — DECLARES_PROPERTY → items.components.chassis_components.SuspensionLever.maxAngle (Runtime property descriptor)
- items.components.chassis_components.SuspensionLever — DECLARES_PROPERTY → items.components.chassis_components.SuspensionLever.minAngle (Runtime property descriptor)
- items.components.chassis_components.SuspensionLever — DECLARES_PROPERTY → items.components.chassis_components.SuspensionLever.startNodeName (Runtime property descriptor)
- items.components.chassis_components.SuspensionLever — DECLARES_PROPERTY → items.components.chassis_components.SuspensionLever.trackNodeName (Runtime property descriptor)
- items.components.chassis_components.SuspensionLever — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.Traces — DECLARES_METHOD → items.components.chassis_components.Traces._asdict (Runtime class dictionary)
- items.components.chassis_components.Traces — DECLARES_METHOD → items.components.chassis_components.Traces._make (Runtime class dictionary)
- items.components.chassis_components.Traces — DECLARES_METHOD → items.components.chassis_components.Traces._replace (Runtime class dictionary)
- items.components.chassis_components.Traces — DECLARES_PROPERTY → items.components.chassis_components.Traces.activePostmortem (Runtime property descriptor)
- items.components.chassis_components.Traces — DECLARES_PROPERTY → items.components.chassis_components.Traces.bufferPrefs (Runtime property descriptor)
- items.components.chassis_components.Traces — DECLARES_PROPERTY → items.components.chassis_components.Traces.centerOffset (Runtime property descriptor)
- items.components.chassis_components.Traces — DECLARES_PROPERTY → items.components.chassis_components.Traces.lodDist (Runtime property descriptor)
- items.components.chassis_components.Traces — DECLARES_PROPERTY → items.components.chassis_components.Traces.size (Runtime property descriptor)
- items.components.chassis_components.Traces — DECLARES_PROPERTY → items.components.chassis_components.Traces.textureSet (Runtime property descriptor)
- items.components.chassis_components.Traces — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.TrackBasicVisualParams — DECLARES_METHOD → items.components.chassis_components.TrackBasicVisualParams._asdict (Runtime class dictionary)
- items.components.chassis_components.TrackBasicVisualParams — DECLARES_METHOD → items.components.chassis_components.TrackBasicVisualParams._make (Runtime class dictionary)
- items.components.chassis_components.TrackBasicVisualParams — DECLARES_METHOD → items.components.chassis_components.TrackBasicVisualParams._replace (Runtime class dictionary)
- items.components.chassis_components.TrackBasicVisualParams — DECLARES_PROPERTY → items.components.chassis_components.TrackBasicVisualParams.lodDist (Runtime property descriptor)
- items.components.chassis_components.TrackBasicVisualParams — DECLARES_PROPERTY → items.components.chassis_components.TrackBasicVisualParams.trackPairs (Runtime property descriptor)
- items.components.chassis_components.TrackBasicVisualParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.TrackDebrisParams — DECLARES_METHOD → items.components.chassis_components.TrackDebrisParams._asdict (Runtime class dictionary)
- items.components.chassis_components.TrackDebrisParams — DECLARES_METHOD → items.components.chassis_components.TrackDebrisParams._make (Runtime class dictionary)
- items.components.chassis_components.TrackDebrisParams — DECLARES_METHOD → items.components.chassis_components.TrackDebrisParams._replace (Runtime class dictionary)
- items.components.chassis_components.TrackDebrisParams — DECLARES_PROPERTY → items.components.chassis_components.TrackDebrisParams.destructionEffect (Runtime property descriptor)
- items.components.chassis_components.TrackDebrisParams — DECLARES_PROPERTY → items.components.chassis_components.TrackDebrisParams.destructionEffectData (Runtime property descriptor)
- items.components.chassis_components.TrackDebrisParams — DECLARES_PROPERTY → items.components.chassis_components.TrackDebrisParams.nodesRemap (Runtime property descriptor)
- items.components.chassis_components.TrackDebrisParams — DECLARES_PROPERTY → items.components.chassis_components.TrackDebrisParams.physicalParams (Runtime property descriptor)
- items.components.chassis_components.TrackDebrisParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.TrackNode — DECLARES_METHOD → items.components.chassis_components.TrackNode._asdict (Runtime class dictionary)
- items.components.chassis_components.TrackNode — DECLARES_METHOD → items.components.chassis_components.TrackNode._make (Runtime class dictionary)
- items.components.chassis_components.TrackNode — DECLARES_METHOD → items.components.chassis_components.TrackNode._replace (Runtime class dictionary)
- items.components.chassis_components.TrackNode — DECLARES_PROPERTY → items.components.chassis_components.TrackNode.backwardElasticityCoeff (Runtime property descriptor)
- items.components.chassis_components.TrackNode — DECLARES_PROPERTY → items.components.chassis_components.TrackNode.damping (Runtime property descriptor)
- items.components.chassis_components.TrackNode — DECLARES_PROPERTY → items.components.chassis_components.TrackNode.elasticity (Runtime property descriptor)
- items.components.chassis_components.TrackNode — DECLARES_PROPERTY → items.components.chassis_components.TrackNode.forwardElasticityCoeff (Runtime property descriptor)
- items.components.chassis_components.TrackNode — DECLARES_PROPERTY → items.components.chassis_components.TrackNode.initialOffset (Runtime property descriptor)
- items.components.chassis_components.TrackNode — DECLARES_PROPERTY → items.components.chassis_components.TrackNode.isLeft (Runtime property descriptor)
- items.components.chassis_components.TrackNode — DECLARES_PROPERTY → items.components.chassis_components.TrackNode.leftNodeName (Runtime property descriptor)
- items.components.chassis_components.TrackNode — DECLARES_PROPERTY → items.components.chassis_components.TrackNode.name (Runtime property descriptor)
- items.components.chassis_components.TrackNode — DECLARES_PROPERTY → items.components.chassis_components.TrackNode.rightNodeName (Runtime property descriptor)
- items.components.chassis_components.TrackNode — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.TrackPairDebris — DECLARES_METHOD → items.components.chassis_components.TrackPairDebris._asdict (Runtime class dictionary)
- items.components.chassis_components.TrackPairDebris — DECLARES_METHOD → items.components.chassis_components.TrackPairDebris._make (Runtime class dictionary)
- items.components.chassis_components.TrackPairDebris — DECLARES_METHOD → items.components.chassis_components.TrackPairDebris._replace (Runtime class dictionary)
- items.components.chassis_components.TrackPairDebris — DECLARES_PROPERTY → items.components.chassis_components.TrackPairDebris.left (Runtime property descriptor)
- items.components.chassis_components.TrackPairDebris — DECLARES_PROPERTY → items.components.chassis_components.TrackPairDebris.right (Runtime property descriptor)
- items.components.chassis_components.TrackPairDebris — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.TrackPairParams — DECLARES_METHOD → items.components.chassis_components.TrackPairParams._asdict (Runtime class dictionary)
- items.components.chassis_components.TrackPairParams — DECLARES_METHOD → items.components.chassis_components.TrackPairParams._make (Runtime class dictionary)
- items.components.chassis_components.TrackPairParams — DECLARES_METHOD → items.components.chassis_components.TrackPairParams._replace (Runtime class dictionary)
- items.components.chassis_components.TrackPairParams — DECLARES_PROPERTY → items.components.chassis_components.TrackPairParams.leftMaterial (Runtime property descriptor)
- items.components.chassis_components.TrackPairParams — DECLARES_PROPERTY → items.components.chassis_components.TrackPairParams.rightMaterial (Runtime property descriptor)
- items.components.chassis_components.TrackPairParams — DECLARES_PROPERTY → items.components.chassis_components.TrackPairParams.textureScale (Runtime property descriptor)
- items.components.chassis_components.TrackPairParams — DECLARES_PROPERTY → items.components.chassis_components.TrackPairParams.tracksDebris (Runtime property descriptor)
- items.components.chassis_components.TrackPairParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.TrackPair — DECLARES_METHOD → items.components.chassis_components.TrackPair._asdict (Runtime class dictionary)
- items.components.chassis_components.TrackPair — DECLARES_METHOD → items.components.chassis_components.TrackPair._make (Runtime class dictionary)
- items.components.chassis_components.TrackPair — DECLARES_METHOD → items.components.chassis_components.TrackPair._replace (Runtime class dictionary)
- items.components.chassis_components.TrackPair — DECLARES_PROPERTY → items.components.chassis_components.TrackPair.breakMode (Runtime property descriptor)
- items.components.chassis_components.TrackPair — DECLARES_PROPERTY → items.components.chassis_components.TrackPair.healthParams (Runtime property descriptor)
- items.components.chassis_components.TrackPair — DECLARES_PROPERTY → items.components.chassis_components.TrackPair.hitTester (Runtime property descriptor)
- items.components.chassis_components.TrackPair — DECLARES_PROPERTY → items.components.chassis_components.TrackPair.hitTesterManager (Runtime property descriptor)
- items.components.chassis_components.TrackPair — DECLARES_PROPERTY → items.components.chassis_components.TrackPair.materials (Runtime property descriptor)
- items.components.chassis_components.TrackPair — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.TrackSplineParams — DECLARES_METHOD → items.components.chassis_components.TrackSplineParams._asdict (Runtime class dictionary)
- items.components.chassis_components.TrackSplineParams — DECLARES_METHOD → items.components.chassis_components.TrackSplineParams._make (Runtime class dictionary)
- items.components.chassis_components.TrackSplineParams — DECLARES_METHOD → items.components.chassis_components.TrackSplineParams._replace (Runtime class dictionary)
- items.components.chassis_components.TrackSplineParams — DECLARES_PROPERTY → items.components.chassis_components.TrackSplineParams.gravity (Runtime property descriptor)
- items.components.chassis_components.TrackSplineParams — DECLARES_PROPERTY → items.components.chassis_components.TrackSplineParams.maxAmplitude (Runtime property descriptor)
- items.components.chassis_components.TrackSplineParams — DECLARES_PROPERTY → items.components.chassis_components.TrackSplineParams.maxOffset (Runtime property descriptor)
- items.components.chassis_components.TrackSplineParams — DECLARES_PROPERTY → items.components.chassis_components.TrackSplineParams.thickness (Runtime property descriptor)
- items.components.chassis_components.TrackSplineParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.WheelGroup — DECLARES_METHOD → items.components.chassis_components.WheelGroup._asdict (Runtime class dictionary)
- items.components.chassis_components.WheelGroup — DECLARES_METHOD → items.components.chassis_components.WheelGroup._make (Runtime class dictionary)
- items.components.chassis_components.WheelGroup — DECLARES_METHOD → items.components.chassis_components.WheelGroup._replace (Runtime class dictionary)
- items.components.chassis_components.WheelGroup — DECLARES_PROPERTY → items.components.chassis_components.WheelGroup.count (Runtime property descriptor)
- items.components.chassis_components.WheelGroup — DECLARES_PROPERTY → items.components.chassis_components.WheelGroup.isLeft (Runtime property descriptor)
- items.components.chassis_components.WheelGroup — DECLARES_PROPERTY → items.components.chassis_components.WheelGroup.radius (Runtime property descriptor)
- items.components.chassis_components.WheelGroup — DECLARES_PROPERTY → items.components.chassis_components.WheelGroup.startIndex (Runtime property descriptor)
- items.components.chassis_components.WheelGroup — DECLARES_PROPERTY → items.components.chassis_components.WheelGroup.template (Runtime property descriptor)
- items.components.chassis_components.WheelGroup — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.WheelsConfig — DECLARES_METHOD → items.components.chassis_components.WheelsConfig._asdict (Runtime class dictionary)
- items.components.chassis_components.WheelsConfig — DECLARES_METHOD → items.components.chassis_components.WheelsConfig._make (Runtime class dictionary)
- items.components.chassis_components.WheelsConfig — DECLARES_METHOD → items.components.chassis_components.WheelsConfig._replace (Runtime class dictionary)
- items.components.chassis_components.WheelsConfig — DECLARES_PROPERTY → items.components.chassis_components.WheelsConfig.groups (Runtime property descriptor)
- items.components.chassis_components.WheelsConfig — DECLARES_PROPERTY → items.components.chassis_components.WheelsConfig.wheels (Runtime property descriptor)
- items.components.chassis_components.WheelsConfig — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.Wheel — DECLARES_METHOD → items.components.chassis_components.Wheel._asdict (Runtime class dictionary)
- items.components.chassis_components.Wheel — DECLARES_METHOD → items.components.chassis_components.Wheel._make (Runtime class dictionary)
- items.components.chassis_components.Wheel — DECLARES_METHOD → items.components.chassis_components.Wheel._replace (Runtime class dictionary)
- items.components.chassis_components.Wheel — DECLARES_PROPERTY → items.components.chassis_components.Wheel.hitTester (Runtime property descriptor)
- items.components.chassis_components.Wheel — DECLARES_PROPERTY → items.components.chassis_components.Wheel.hitTesterManager (Runtime property descriptor)
- items.components.chassis_components.Wheel — DECLARES_PROPERTY → items.components.chassis_components.Wheel.index (Runtime property descriptor)
- items.components.chassis_components.Wheel — DECLARES_PROPERTY → items.components.chassis_components.Wheel.isLeading (Runtime property descriptor)
- items.components.chassis_components.Wheel — DECLARES_PROPERTY → items.components.chassis_components.Wheel.isLeft (Runtime property descriptor)
- items.components.chassis_components.Wheel — DECLARES_PROPERTY → items.components.chassis_components.Wheel.leadingSyncAngle (Runtime property descriptor)
- items.components.chassis_components.Wheel — DECLARES_PROPERTY → items.components.chassis_components.Wheel.materials (Runtime property descriptor)
- items.components.chassis_components.Wheel — DECLARES_PROPERTY → items.components.chassis_components.Wheel.nodeName (Runtime property descriptor)
- items.components.chassis_components.Wheel — DECLARES_PROPERTY → items.components.chassis_components.Wheel.position (Runtime property descriptor)
- items.components.chassis_components.Wheel — DECLARES_PROPERTY → items.components.chassis_components.Wheel.radius (Runtime property descriptor)
- items.components.chassis_components.Wheel — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components — IMPORTS → items.components.path_builder (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:57Z | runtime_introspection | Read-only REPL inventory: 168 symbols and 164 relationships.
