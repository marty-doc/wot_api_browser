# GUI runtime API

- Module: GUI
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:30Z
- Symbols: 387
- Resources: 0

## Runtime symbols

### GUI

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "AABB", 
    "Attachment", 
    "ClipShader", 
    "ColourShader", 
    "Flash", 
    "FlashText", 
    "Frame2", 
    "GUIComponentColour", 
    "GUIComponentPosition", 
    "GUIComponentSize", 
    "GUIShader", 
    "InputCursor", 
    "MatrixShader", 
    "MouseCursor", 
    "Simple", 
    "SimpleGUI", 
    "Text", 
    "WGAbstractGunMarkerDataProvider", 
    "WGAimFlash", 
    "WGBinoculars", 
    "WGCrosshairFlash", 
    "WGDirectionIndicatorFlash", 
    "WGGunMarkerDataProvider", 
    "WGHangarVehicleMarker", 
    "WGHitIndicatorFlash", 
    "WGMarkerPositionController", 
    "WGMinimapFlashAS3", 
    "WGPredictionIndicatorFlash", 
    "WGPveMinimapGUIComponentAS3", 
    "WGSPGCrosshairFlash", 
    "WGSPGGunMarkerDataProvider", 
    "WGScrollingMinimapGUIComponentAS3", 
    "WGTankIndicatorFlash", 
    "WGTrajectoryDrawer", 
    "WGUIBackgroundBlur", 
    "WGUIOptimizer", 
    "WGVehicleCustomizationAnchors", 
    "WGVehicleMagneticAimMarkerMatrixProvider", 
    "WGVehicleMarkerMP", 
    "WGVehicleMarkersCanvasFlashAS3", 
    "WGVehicleMarkersMatrixProvider", 
    "Window", 
    "WorldToClipMP", 
    "WulfFlashComponent", 
    "addRoot", 
    "delRoot", 
    "enableBackgroundBlurFeature", 
    "enableBlurDirection", 
    "enableMarkerDebugDraw", 
    "handleAxisEvent", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "load", 
    "mcursor", 
    "printRoots", 
    "reSort", 
    "roots", 
    "screenResolution", 
    "setBackgroundBlurApplianceType", 
    "setBackgroundBlurType", 
    "setBlurAlphaParams", 
    "setBlurCenter", 
    "setBlurDispatches", 
    "setBlurIntensity", 
    "setBlurMipsCount", 
    "setBlurParams", 
    "setDragDistance", 
    "setHorizontalBlurAlphas", 
    "setHorizontalBlurParams", 
    "setRadialApplianceBlurRadius", 
    "setResolutionOverride", 
    "setVerticalBlurAlphas", 
    "setVerticalBlurParams", 
    "switchArmorInspectorCursor", 
    "syncMousePosition", 
    "wg_setGlyphCacheParams"
  ]
}

### GUI.AABB

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "absoluteSubspace", 
    "alwaysDisplayChildren", 
    "clipSpaceSource", 
    "clipToBox", 
    "offsetSubspace", 
    "source"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GUI.AABB.absoluteSubspace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.AABB"
}

### GUI.AABB.alwaysDisplayChildren

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.AABB"
}

### GUI.AABB.clipSpaceSource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.AABB"
}

### GUI.AABB.clipToBox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.AABB"
}

### GUI.AABB.offsetSubspace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.AABB"
}

### GUI.AABB.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.AABB"
}

### GUI.Attachment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "component", 
    "faceCamera"
  ], 
  "bases": [
    "BigWorld.PyAttachment"
  ]
}

### GUI.Attachment.component

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Attachment"
}

### GUI.Attachment.faceCamera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Attachment"
}

### GUI.ClipShader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CLIP_DOWN", 
    "CLIP_LEFT", 
    "CLIP_RIGHT", 
    "CLIP_UP", 
    "Mode", 
    "currentValue", 
    "delay", 
    "dynElement", 
    "dynValue", 
    "mode", 
    "reset", 
    "slant", 
    "speed", 
    "value"
  ], 
  "bases": [
    "GUI.GUIShader"
  ]
}

### GUI.ClipShader.currentValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.ClipShader"
}

### GUI.ClipShader.delay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ClipShader"
}

### GUI.ClipShader.dynElement

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ClipShader"
}

### GUI.ClipShader.dynValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ClipShader"
}

### GUI.ClipShader.mode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ClipShader"
}

### GUI.ClipShader.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: GUI.ClipShader) -> None


Attributes JSON:
{
  "owner_class": "GUI.ClipShader", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: GUI.ClipShader) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.ClipShader.slant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ClipShader"
}

### GUI.ClipShader.speed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ClipShader"
}

### GUI.ClipShader.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ClipShader"
}

### GUI.ColourShader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "colourProvider", 
    "currentValue", 
    "end", 
    "middle", 
    "reset", 
    "start", 
    "value"
  ], 
  "bases": [
    "GUI.GUIShader"
  ]
}

### GUI.ColourShader.colourProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ColourShader"
}

### GUI.ColourShader.currentValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.ColourShader"
}

### GUI.ColourShader.end

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ColourShader"
}

### GUI.ColourShader.middle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ColourShader"
}

### GUI.ColourShader.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: GUI.ColourShader) -> None


Attributes JSON:
{
  "owner_class": "GUI.ColourShader", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: GUI.ColourShader) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.ColourShader.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ColourShader"
}

### GUI.ColourShader.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.ColourShader"
}

### GUI.Flash

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "movie", 
    "moviePath", 
    "wg_inputKeyMode"
  ], 
  "bases": [
    "GUI.Simple"
  ]
}

### GUI.Flash.movie

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.Flash"
}

### GUI.Flash.moviePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.Flash"
}

### GUI.Flash.wg_inputKeyMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Flash"
}

### GUI.FlashText

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "explicitSize", 
    "font", 
    "fontSize", 
    "multiline", 
    "reset", 
    "stringDimensions", 
    "stringWidth", 
    "text", 
    "underline", 
    "wordWrap"
  ], 
  "bases": [
    "GUI.Simple"
  ]
}

### GUI.FlashText.explicitSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.FlashText"
}

### GUI.FlashText.font

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.FlashText"
}

### GUI.FlashText.fontSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.FlashText"
}

### GUI.FlashText.multiline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.FlashText"
}

### GUI.FlashText.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: GUI.FlashText) -> None


Attributes JSON:
{
  "owner_class": "GUI.FlashText", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: GUI.FlashText) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.FlashText.stringDimensions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stringDimensions(self: GUI.FlashText, arg0: unicode) -> Tuple[int, int]


Attributes JSON:
{
  "owner_class": "GUI.FlashText", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stringDimensions(self: GUI.FlashText, arg0: unicode) -> Tuple[int, int]\n", 
    "kind": "native_callable"
  }
}

### GUI.FlashText.stringWidth

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stringWidth(self: GUI.FlashText, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "GUI.FlashText", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stringWidth(self: GUI.FlashText, arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### GUI.FlashText.text

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.FlashText"
}

### GUI.FlashText.underline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.FlashText"
}

### GUI.FlashText.wordWrap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.FlashText"
}

### GUI.Frame2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "GUI.Simple"
  ]
}

### GUI.GUIComponentColour

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "tuple", 
    "w", 
    "x", 
    "y", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GUI.GUIComponentColour.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: GUI.GUIComponentColour, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentColour", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: GUI.GUIComponentColour, arg0: Vector4) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentColour.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: GUI.GUIComponentColour, arg0: Vector4) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentColour", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: GUI.GUIComponentColour, arg0: Vector4) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentColour.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: GUI.GUIComponentColour, arg0: Vector4) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentColour", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: GUI.GUIComponentColour, arg0: Vector4) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentColour.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: GUI.GUIComponentColour, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentColour", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: GUI.GUIComponentColour, arg0: Vector4) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentColour.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: GUI.GUIComponentColour, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentColour", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: GUI.GUIComponentColour, arg0: Vector4) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentColour.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: GUI.GUIComponentColour, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentColour", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: GUI.GUIComponentColour, arg0: Vector4) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentColour.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: GUI.GUIComponentColour) -> Vector4


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentColour", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: GUI.GUIComponentColour) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentColour.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: GUI.GUIComponentColour) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentColour", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: GUI.GUIComponentColour) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentColour.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.GUIComponentColour"
}

### GUI.GUIComponentColour.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.GUIComponentColour"
}

### GUI.GUIComponentColour.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.GUIComponentColour"
}

### GUI.GUIComponentColour.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: GUI.GUIComponentColour) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentColour", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: GUI.GUIComponentColour) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentColour.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: GUI.GUIComponentColour) -> None


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentColour", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: GUI.GUIComponentColour) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentColour.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: GUI.GUIComponentColour, arg0: float) -> Vector4

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentColour", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: GUI.GUIComponentColour, arg0: float) -> Vector4\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentColour.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: GUI.GUIComponentColour, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentColour", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: GUI.GUIComponentColour, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentColour.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: GUI.GUIComponentColour, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentColour", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: GUI.GUIComponentColour, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentColour.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: GUI.GUIComponentColour, arg0: Vector4) -> bool


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentColour", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: GUI.GUIComponentColour, arg0: Vector4) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentColour.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: GUI.GUIComponentColour) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentColour", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: GUI.GUIComponentColour) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentColour.w

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.GUIComponentColour"
}

### GUI.GUIComponentColour.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.GUIComponentColour"
}

### GUI.GUIComponentColour.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.GUIComponentColour"
}

### GUI.GUIComponentColour.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.GUIComponentColour"
}

### GUI.GUIComponentPosition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GUI.GUIComponentPosition.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: GUI.GUIComponentPosition, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: GUI.GUIComponentPosition, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: GUI.GUIComponentPosition, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: GUI.GUIComponentPosition, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: GUI.GUIComponentPosition, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: GUI.GUIComponentPosition, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: GUI.GUIComponentPosition, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: GUI.GUIComponentPosition, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: GUI.GUIComponentPosition, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: GUI.GUIComponentPosition, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: GUI.GUIComponentPosition, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: GUI.GUIComponentPosition, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: GUI.GUIComponentPosition, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: GUI.GUIComponentPosition, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: GUI.GUIComponentPosition) -> Vector3


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: GUI.GUIComponentPosition) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: GUI.GUIComponentPosition) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: GUI.GUIComponentPosition) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.GUIComponentPosition"
}

### GUI.GUIComponentPosition.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: GUI.GUIComponentPosition) -> bool


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: GUI.GUIComponentPosition) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.GUIComponentPosition"
}

### GUI.GUIComponentPosition.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.GUIComponentPosition"
}

### GUI.GUIComponentPosition.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: GUI.GUIComponentPosition) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: GUI.GUIComponentPosition) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: GUI.GUIComponentPosition) -> None


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: GUI.GUIComponentPosition) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.GUIComponentPosition"
}

### GUI.GUIComponentPosition.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: GUI.GUIComponentPosition, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: GUI.GUIComponentPosition, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: GUI.GUIComponentPosition, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: GUI.GUIComponentPosition, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: GUI.GUIComponentPosition, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: GUI.GUIComponentPosition, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: GUI.GUIComponentPosition, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: GUI.GUIComponentPosition, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: GUI.GUIComponentPosition, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: GUI.GUIComponentPosition, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: GUI.GUIComponentPosition) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentPosition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: GUI.GUIComponentPosition) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentPosition.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.GUIComponentPosition"
}

### GUI.GUIComponentPosition.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.GUIComponentPosition"
}

### GUI.GUIComponentPosition.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.GUIComponentPosition"
}

### GUI.GUIComponentPosition.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.GUIComponentPosition"
}

### GUI.GUIComponentSize

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GUI.GUIComponentSize.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: GUI.GUIComponentSize, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentSize", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: GUI.GUIComponentSize, arg0: Vector2) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentSize.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: GUI.GUIComponentSize, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentSize", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: GUI.GUIComponentSize, arg0: Vector2) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentSize.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: GUI.GUIComponentSize, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentSize", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: GUI.GUIComponentSize, arg0: Vector2) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentSize.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: GUI.GUIComponentSize, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentSize", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: GUI.GUIComponentSize, arg0: Vector2) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentSize.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: GUI.GUIComponentSize, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentSize", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: GUI.GUIComponentSize, arg0: Vector2) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentSize.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: GUI.GUIComponentSize, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentSize", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: GUI.GUIComponentSize, arg0: Vector2) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentSize.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: GUI.GUIComponentSize, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentSize", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: GUI.GUIComponentSize, arg0: Vector2) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentSize.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: GUI.GUIComponentSize) -> Vector2


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentSize", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: GUI.GUIComponentSize) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentSize.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: GUI.GUIComponentSize) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentSize", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: GUI.GUIComponentSize) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentSize.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.GUIComponentSize"
}

### GUI.GUIComponentSize.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.GUIComponentSize"
}

### GUI.GUIComponentSize.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.GUIComponentSize"
}

### GUI.GUIComponentSize.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: GUI.GUIComponentSize) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentSize", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: GUI.GUIComponentSize) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentSize.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: GUI.GUIComponentSize) -> None


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentSize", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: GUI.GUIComponentSize) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentSize.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: GUI.GUIComponentSize, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentSize", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: GUI.GUIComponentSize, arg0: float) -> Vector2\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentSize.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: GUI.GUIComponentSize, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentSize", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: GUI.GUIComponentSize, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentSize.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: GUI.GUIComponentSize, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentSize", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: GUI.GUIComponentSize, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentSize.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: GUI.GUIComponentSize, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentSize", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: GUI.GUIComponentSize, arg0: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentSize.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: GUI.GUIComponentSize, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentSize", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: GUI.GUIComponentSize, arg0: Vector2) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentSize.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: GUI.GUIComponentSize) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "GUI.GUIComponentSize", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: GUI.GUIComponentSize) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### GUI.GUIComponentSize.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.GUIComponentSize"
}

### GUI.GUIComponentSize.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.GUIComponentSize"
}

### GUI.GUIShader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GUI.InputCursor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GUI.MatrixShader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "blend", 
    "eta", 
    "reset", 
    "target", 
    "wg_targetUpdating"
  ], 
  "bases": [
    "GUI.GUIShader"
  ]
}

### GUI.MatrixShader.blend

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MatrixShader"
}

### GUI.MatrixShader.eta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MatrixShader"
}

### GUI.MatrixShader.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: GUI.MatrixShader) -> None


Attributes JSON:
{
  "owner_class": "GUI.MatrixShader", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: GUI.MatrixShader) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.MatrixShader.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MatrixShader"
}

### GUI.MatrixShader.wg_targetUpdating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MatrixShader"
}

### GUI.MouseCursor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "active", 
    "clipped", 
    "dynamic", 
    "hotSpot", 
    "inFocus", 
    "inWindow", 
    "position", 
    "shape", 
    "visible"
  ], 
  "bases": [
    "GUI.InputCursor"
  ]
}

### GUI.MouseCursor.active

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.MouseCursor"
}

### GUI.MouseCursor.clipped

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MouseCursor"
}

### GUI.MouseCursor.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MouseCursor"
}

### GUI.MouseCursor.hotSpot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MouseCursor"
}

### GUI.MouseCursor.inFocus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.MouseCursor"
}

### GUI.MouseCursor.inWindow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.MouseCursor"
}

### GUI.MouseCursor.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MouseCursor"
}

### GUI.MouseCursor.shape

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MouseCursor"
}

### GUI.MouseCursor.visible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.MouseCursor"
}

### GUI.Simple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "ADD", 
    "ADD_SIGNED", 
    "ALPHA_TEST", 
    "BLEND", 
    "BLEND2X", 
    "BLEND_COLOUR", 
    "BLEND_INVERSE_ALPHA", 
    "BLEND_INVERSE_COLOUR", 
    "BOTTOM", 
    "CENTER", 
    "CLIP", 
    "LEFT", 
    "LEGACY", 
    "LINEAR", 
    "MODULATE2X", 
    "NONE", 
    "PIXEL", 
    "POINT", 
    "RIGHT", 
    "SOLID", 
    "TOP", 
    "addChild", 
    "addShader", 
    "angle", 
    "children", 
    "colour", 
    "crossFocus", 
    "delChild", 
    "delShader", 
    "dragFocus", 
    "drawWithRestrictedViewPort", 
    "dropFocus", 
    "eFilterType", 
    "eHAnchor", 
    "eMaterialFX", 
    "ePositionMode", 
    "eSizeMode", 
    "eVAnchor", 
    "filterType", 
    "flip", 
    "focus", 
    "handleAxisEvent", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "hasChild", 
    "height", 
    "heightMode", 
    "heightRelative", 
    "hitTest", 
    "horizontalAnchor", 
    "horizontalPositionMode", 
    "localToScreen", 
    "materialFX", 
    "mouseButtonFocus", 
    "moveFocus", 
    "parent", 
    "pixelSnap", 
    "position", 
    "reSort", 
    "save", 
    "screenToLocal", 
    "script", 
    "shaders", 
    "size", 
    "textureName", 
    "tileHeight", 
    "tileWidth", 
    "tiled", 
    "verticalAnchor", 
    "verticalPositionMode", 
    "visible", 
    "visibleInAppFocusOnly", 
    "width", 
    "widthMode", 
    "widthRelative"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GUI.Simple.addChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addChild(self: GUI.Simple, object: BW::ScriptObject, name: Optional[unicode] = None) -> None


Attributes JSON:
{
  "owner_class": "GUI.Simple", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addChild(self: GUI.Simple, object: BW::ScriptObject, name: Optional[unicode] = None) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.Simple.addShader

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addShader(self: GUI.Simple, shader: GUI.GUIShader, name: Optional[unicode] = None) -> None


Attributes JSON:
{
  "owner_class": "GUI.Simple", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addShader(self: GUI.Simple, shader: GUI.GUIShader, name: Optional[unicode] = None) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.Simple.angle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.children

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.colour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.crossFocus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.delChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

delChild(self: GUI.Simple, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "GUI.Simple", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "delChild(self: GUI.Simple, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.Simple.delShader

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

delShader(self: GUI.Simple, arg0: Union[GUI.GUIShader, unicode]) -> None


Attributes JSON:
{
  "owner_class": "GUI.Simple", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "delShader(self: GUI.Simple, arg0: Union[GUI.GUIShader, unicode]) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.Simple.dragFocus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.drawWithRestrictedViewPort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.dropFocus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.filterType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.flip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.focus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.handleAxisEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleAxisEvent(self: GUI.Simple, arg0: AxisEvent) -> bool


Attributes JSON:
{
  "owner_class": "GUI.Simple", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleAxisEvent(self: GUI.Simple, arg0: AxisEvent) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.Simple.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleKeyEvent(self: GUI.Simple, arg0: KeyEvent) -> bool


Attributes JSON:
{
  "owner_class": "GUI.Simple", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleKeyEvent(self: GUI.Simple, arg0: KeyEvent) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.Simple.handleMouseEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMouseEvent(self: GUI.Simple, arg0: MouseEvent) -> bool


Attributes JSON:
{
  "owner_class": "GUI.Simple", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleMouseEvent(self: GUI.Simple, arg0: MouseEvent) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.Simple.hasChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hasChild(self: GUI.Simple, arg0: GUI.Simple, arg1: bool) -> bool


Attributes JSON:
{
  "owner_class": "GUI.Simple", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "hasChild(self: GUI.Simple, arg0: GUI.Simple, arg1: bool) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.Simple.height

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.heightMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.heightRelative

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.hitTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hitTest(self: GUI.Simple, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "GUI.Simple", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "hitTest(self: GUI.Simple, arg0: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.Simple.horizontalAnchor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.horizontalPositionMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.localToScreen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

localToScreen(self: GUI.Simple, arg0: Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "GUI.Simple", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "localToScreen(self: GUI.Simple, arg0: Vector2) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### GUI.Simple.materialFX

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.mouseButtonFocus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.moveFocus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.pixelSnap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.reSort

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reSort(self: GUI.Simple) -> None


Attributes JSON:
{
  "owner_class": "GUI.Simple", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reSort(self: GUI.Simple) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.Simple.save

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

save(self: GUI.Simple, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "GUI.Simple", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "save(self: GUI.Simple, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.Simple.screenToLocal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

screenToLocal(self: GUI.Simple, arg0: Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "GUI.Simple", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "screenToLocal(self: GUI.Simple, arg0: Vector2) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### GUI.Simple.script

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.shaders

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.textureName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.tileHeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.tileWidth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.tiled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.verticalAnchor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.verticalPositionMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.visible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.visibleInAppFocusOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.width

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.widthMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.Simple.widthRelative

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Simple"
}

### GUI.SimpleGUI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GUI.Text

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "colourFormatting", 
    "explicitSize", 
    "font", 
    "multiline", 
    "reset", 
    "stringDimensions", 
    "stringWidth", 
    "text"
  ], 
  "bases": [
    "GUI.Simple"
  ]
}

### GUI.Text.colourFormatting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Text"
}

### GUI.Text.explicitSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Text"
}

### GUI.Text.font

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Text"
}

### GUI.Text.multiline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Text"
}

### GUI.Text.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: GUI.Text) -> None


Attributes JSON:
{
  "owner_class": "GUI.Text", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: GUI.Text) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.Text.stringDimensions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stringDimensions(self: GUI.Text, arg0: unicode) -> Tuple[int, int]


Attributes JSON:
{
  "owner_class": "GUI.Text", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stringDimensions(self: GUI.Text, arg0: unicode) -> Tuple[int, int]\n", 
    "kind": "native_callable"
  }
}

### GUI.Text.stringWidth

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stringWidth(self: GUI.Text, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "GUI.Text", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stringWidth(self: GUI.Text, arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### GUI.Text.text

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Text"
}

### GUI.WGAbstractGunMarkerDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "positionMatrixProvider", 
    "setStartSizes", 
    "sizeConstraint", 
    "updateSizes"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GUI.WGAbstractGunMarkerDataProvider.positionMatrixProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGAbstractGunMarkerDataProvider"
}

### GUI.WGAbstractGunMarkerDataProvider.setStartSizes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setStartSizes(self: GUI.WGAbstractGunMarkerDataProvider, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGAbstractGunMarkerDataProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setStartSizes(self: GUI.WGAbstractGunMarkerDataProvider, arg0: float, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGAbstractGunMarkerDataProvider.sizeConstraint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGAbstractGunMarkerDataProvider"
}

### GUI.WGAbstractGunMarkerDataProvider.updateSizes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

updateSizes(self: GUI.WGAbstractGunMarkerDataProvider, arg0: float, arg1: float, arg2: float, arg3: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGAbstractGunMarkerDataProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "updateSizes(self: GUI.WGAbstractGunMarkerDataProvider, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGAimFlash

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "updateMarkerPos"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

### GUI.WGAimFlash.updateMarkerPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

updateMarkerPos(self: GUI.WGAimFlash, arg0: Vector3, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGAimFlash", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "updateMarkerPos(self: GUI.WGAimFlash, arg0: Vector3, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGBinoculars

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getEnabled", 
    "resetTextures", 
    "setBackgroundTexture", 
    "setColorGradingTexture", 
    "setDistortionTexture", 
    "setEnableLensEffects", 
    "setEnabled", 
    "setMaskCenter", 
    "setParams"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GUI.WGBinoculars.getEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getEnabled(self: GUI.WGBinoculars) -> bool


Attributes JSON:
{
  "owner_class": "GUI.WGBinoculars", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getEnabled(self: GUI.WGBinoculars) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.WGBinoculars.resetTextures

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resetTextures(self: GUI.WGBinoculars) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGBinoculars", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "resetTextures(self: GUI.WGBinoculars) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGBinoculars.setBackgroundTexture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setBackgroundTexture(self: GUI.WGBinoculars, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGBinoculars", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setBackgroundTexture(self: GUI.WGBinoculars, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGBinoculars.setColorGradingTexture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setColorGradingTexture(self: GUI.WGBinoculars, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGBinoculars", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setColorGradingTexture(self: GUI.WGBinoculars, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGBinoculars.setDistortionTexture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setDistortionTexture(self: GUI.WGBinoculars, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGBinoculars", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setDistortionTexture(self: GUI.WGBinoculars, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGBinoculars.setEnableLensEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setEnableLensEffects(self: GUI.WGBinoculars, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGBinoculars", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setEnableLensEffects(self: GUI.WGBinoculars, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGBinoculars.setEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setEnabled(self: GUI.WGBinoculars, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGBinoculars", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setEnabled(self: GUI.WGBinoculars, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGBinoculars.setMaskCenter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMaskCenter(self: GUI.WGBinoculars, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGBinoculars", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMaskCenter(self: GUI.WGBinoculars, arg0: float, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGBinoculars.setParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setParams(self: GUI.WGBinoculars, arg0: float, arg1: float, arg2: float, arg3: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGBinoculars", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setParams(self: GUI.WGBinoculars, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGCrosshairFlash

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "clearDataProvider", 
    "setDataProvider"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

### GUI.WGCrosshairFlash.clearDataProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clearDataProvider(self: GUI.WGCrosshairFlash) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGCrosshairFlash", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clearDataProvider(self: GUI.WGCrosshairFlash) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGCrosshairFlash.setDataProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setDataProvider(self: GUI.WGCrosshairFlash, arg0: BW::ScaleformBW::WGGunMarkerDataProvider) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGCrosshairFlash", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setDataProvider(self: GUI.WGCrosshairFlash, arg0: BW::ScaleformBW::WGGunMarkerDataProvider) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGDirectionIndicatorFlash

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "position3D", 
    "relativeRadius", 
    "showAlways"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

### GUI.WGDirectionIndicatorFlash.position3D

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGDirectionIndicatorFlash"
}

### GUI.WGDirectionIndicatorFlash.relativeRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGDirectionIndicatorFlash"
}

### GUI.WGDirectionIndicatorFlash.showAlways

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGDirectionIndicatorFlash"
}

### GUI.WGGunMarkerDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "GUI.WGAbstractGunMarkerDataProvider"
  ]
}

### GUI.WGHangarVehicleMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "markerSetActive", 
    "setMarker"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GUI.WGHangarVehicleMarker.markerSetActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

markerSetActive(self: GUI.WGHangarVehicleMarker, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGHangarVehicleMarker", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "markerSetActive(self: GUI.WGHangarVehicleMarker, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGHangarVehicleMarker.setMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMarker(self: GUI.WGHangarVehicleMarker, arg0: _Scaleform.PyGFxDisplayObject, arg1: Math.MatrixProvider) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGHangarVehicleMarker", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMarker(self: GUI.WGHangarVehicleMarker, arg0: _Scaleform.PyGFxDisplayObject, arg1: Math.MatrixProvider) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGHitIndicatorFlash

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "invoke", 
    "offsetRotationElementsInDegree", 
    "setGlobalYaw", 
    "useInvertCameraView"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

### GUI.WGHitIndicatorFlash.invoke

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invoke(self: GUI.WGHitIndicatorFlash, arg0: unicode, arg1: BW::ScriptObject) -> object


Attributes JSON:
{
  "owner_class": "GUI.WGHitIndicatorFlash", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invoke(self: GUI.WGHitIndicatorFlash, arg0: unicode, arg1: BW::ScriptObject) -> object\n", 
    "kind": "native_callable"
  }
}

### GUI.WGHitIndicatorFlash.offsetRotationElementsInDegree

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

offsetRotationElementsInDegree(self: GUI.WGHitIndicatorFlash, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGHitIndicatorFlash", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "offsetRotationElementsInDegree(self: GUI.WGHitIndicatorFlash, arg0: float, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGHitIndicatorFlash.setGlobalYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setGlobalYaw(self: GUI.WGHitIndicatorFlash, arg0: unicode, arg1: float) -> bool


Attributes JSON:
{
  "owner_class": "GUI.WGHitIndicatorFlash", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setGlobalYaw(self: GUI.WGHitIndicatorFlash, arg0: unicode, arg1: float) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.WGHitIndicatorFlash.useInvertCameraView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGHitIndicatorFlash"
}

### GUI.WGMarkerPositionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "add", 
    "clear", 
    "remove"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GUI.WGMarkerPositionController.add

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

add(*args, **kwargs)
Overloaded function.

1. add(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel, arg1: Vector3) -> None

2. add(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel, arg1: Math.MatrixProvider) -> None

3. add(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel, arg1: BW::ScaleformBW::WGVehicleMarkersMatrixProvider) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGMarkerPositionController", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "add(*args, **kwargs)\nOverloaded function.\n\n1. add(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel, arg1: Vector3) -> None\n\n2. add(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel, arg1: Math.MatrixProvider) -> None\n\n3. add(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel, arg1: BW::ScaleformBW::WGVehicleMarkersMatrixProvider) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGMarkerPositionController.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: GUI.WGMarkerPositionController) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGMarkerPositionController", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: GUI.WGMarkerPositionController) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGMarkerPositionController.remove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

remove(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGMarkerPositionController", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "remove(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGMinimapFlashAS3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addEntry", 
    "delEntry", 
    "entryInvoke", 
    "entrySetActive", 
    "entrySetMatrix", 
    "mapSize", 
    "moveEntry", 
    "setArenaBB", 
    "setBackground"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

### GUI.WGMinimapFlashAS3.addEntry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addEntry(self: GUI.WGMinimapFlashAS3, symbolName: unicode, containerName: unicode, matrix: Math.MatrixProvider = None, isActive: bool = False, bitMaskProps: int = 4294967295L) -> int


Attributes JSON:
{
  "owner_class": "GUI.WGMinimapFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addEntry(self: GUI.WGMinimapFlashAS3, symbolName: unicode, containerName: unicode, matrix: Math.MatrixProvider = None, isActive: bool = False, bitMaskProps: int = 4294967295L) -> int\n", 
    "kind": "native_callable"
  }
}

### GUI.WGMinimapFlashAS3.delEntry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

delEntry(self: GUI.WGMinimapFlashAS3, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGMinimapFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "delEntry(self: GUI.WGMinimapFlashAS3, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGMinimapFlashAS3.entryInvoke

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

entryInvoke(self: GUI.WGMinimapFlashAS3, arg0: int, arg1: BW::ScriptObject) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "GUI.WGMinimapFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "entryInvoke(self: GUI.WGMinimapFlashAS3, arg0: int, arg1: BW::ScriptObject) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### GUI.WGMinimapFlashAS3.entrySetActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

entrySetActive(self: GUI.WGMinimapFlashAS3, arg0: int, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGMinimapFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "entrySetActive(self: GUI.WGMinimapFlashAS3, arg0: int, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGMinimapFlashAS3.entrySetMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

entrySetMatrix(self: GUI.WGMinimapFlashAS3, arg0: int, arg1: Math.MatrixProvider) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGMinimapFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "entrySetMatrix(self: GUI.WGMinimapFlashAS3, arg0: int, arg1: Math.MatrixProvider) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGMinimapFlashAS3.mapSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGMinimapFlashAS3"
}

### GUI.WGMinimapFlashAS3.moveEntry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

moveEntry(self: GUI.WGMinimapFlashAS3, arg0: int, arg1: unicode) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGMinimapFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "moveEntry(self: GUI.WGMinimapFlashAS3, arg0: int, arg1: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGMinimapFlashAS3.setArenaBB

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setArenaBB(self: GUI.WGMinimapFlashAS3, arg0: Vector2, arg1: Vector2) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGMinimapFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setArenaBB(self: GUI.WGMinimapFlashAS3, arg0: Vector2, arg1: Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGMinimapFlashAS3.setBackground

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setBackground(self: GUI.WGMinimapFlashAS3, arg0: BigWorld.ITextureProvider) -> bool


Attributes JSON:
{
  "owner_class": "GUI.WGMinimapFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setBackground(self: GUI.WGMinimapFlashAS3, arg0: BigWorld.ITextureProvider) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.WGPredictionIndicatorFlash

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "invoke", 
    "setGlobalYaw", 
    "useInvertCameraView"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

### GUI.WGPredictionIndicatorFlash.invoke

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invoke(self: GUI.WGPredictionIndicatorFlash, arg0: unicode, arg1: BW::ScriptObject) -> object


Attributes JSON:
{
  "owner_class": "GUI.WGPredictionIndicatorFlash", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invoke(self: GUI.WGPredictionIndicatorFlash, arg0: unicode, arg1: BW::ScriptObject) -> object\n", 
    "kind": "native_callable"
  }
}

### GUI.WGPredictionIndicatorFlash.setGlobalYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setGlobalYaw(self: GUI.WGPredictionIndicatorFlash, arg0: unicode, arg1: float) -> bool


Attributes JSON:
{
  "owner_class": "GUI.WGPredictionIndicatorFlash", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setGlobalYaw(self: GUI.WGPredictionIndicatorFlash, arg0: unicode, arg1: float) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.WGPredictionIndicatorFlash.useInvertCameraView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGPredictionIndicatorFlash"
}

### GUI.WGPveMinimapGUIComponentAS3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "setAnimationParameters", 
    "setMinimapCenterEntry", 
    "setVisibleRect", 
    "setZoom"
  ], 
  "bases": [
    "GUI.WGMinimapFlashAS3"
  ]
}

### GUI.WGPveMinimapGUIComponentAS3.setAnimationParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setAnimationParameters(self: GUI.WGPveMinimapGUIComponentAS3, arg0: float, arg1: float, arg2: float, arg3: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGPveMinimapGUIComponentAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setAnimationParameters(self: GUI.WGPveMinimapGUIComponentAS3, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGPveMinimapGUIComponentAS3.setMinimapCenterEntry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMinimapCenterEntry(self: GUI.WGPveMinimapGUIComponentAS3, entityID: int, time: float = -1.0) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGPveMinimapGUIComponentAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMinimapCenterEntry(self: GUI.WGPveMinimapGUIComponentAS3, entityID: int, time: float = -1.0) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGPveMinimapGUIComponentAS3.setVisibleRect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVisibleRect(self: GUI.WGPveMinimapGUIComponentAS3, bl: Vector2, tr: Vector2, time: float = -1.0) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGPveMinimapGUIComponentAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVisibleRect(self: GUI.WGPveMinimapGUIComponentAS3, bl: Vector2, tr: Vector2, time: float = -1.0) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGPveMinimapGUIComponentAS3.setZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZoom(self: GUI.WGPveMinimapGUIComponentAS3, zoom: float, time: float = -1.0) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGPveMinimapGUIComponentAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setZoom(self: GUI.WGPveMinimapGUIComponentAS3, zoom: float, time: float = -1.0) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGSPGCrosshairFlash

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clearDataProvider", 
    "setDataProvider", 
    "setPointsBaseScale"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

### GUI.WGSPGCrosshairFlash.clearDataProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clearDataProvider(self: GUI.WGSPGCrosshairFlash) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGSPGCrosshairFlash", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clearDataProvider(self: GUI.WGSPGCrosshairFlash) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGSPGCrosshairFlash.setDataProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setDataProvider(self: GUI.WGSPGCrosshairFlash, arg0: GUI.WGSPGGunMarkerDataProvider) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGSPGCrosshairFlash", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setDataProvider(self: GUI.WGSPGCrosshairFlash, arg0: GUI.WGSPGGunMarkerDataProvider) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGSPGCrosshairFlash.setPointsBaseScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPointsBaseScale(self: GUI.WGSPGCrosshairFlash, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGSPGCrosshairFlash", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPointsBaseScale(self: GUI.WGSPGCrosshairFlash, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGSPGGunMarkerDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "enableSmoothFiltering", 
    "getPointsInside", 
    "maxTime", 
    "relaxTime", 
    "reset", 
    "serverTickLength", 
    "setRelaxTime", 
    "setupConicDispersion", 
    "setupFlatRadialDispersion", 
    "sizeScaleRate", 
    "update"
  ], 
  "bases": [
    "GUI.WGAbstractGunMarkerDataProvider"
  ]
}

### GUI.WGSPGGunMarkerDataProvider.enableSmoothFiltering

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGSPGGunMarkerDataProvider"
}

### GUI.WGSPGGunMarkerDataProvider.getPointsInside

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getPointsInside(self: GUI.WGSPGGunMarkerDataProvider, arg0: List[Vector3]) -> BW::ScriptList


Attributes JSON:
{
  "owner_class": "GUI.WGSPGGunMarkerDataProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getPointsInside(self: GUI.WGSPGGunMarkerDataProvider, arg0: List[Vector3]) -> BW::ScriptList\n", 
    "kind": "native_callable"
  }
}

### GUI.WGSPGGunMarkerDataProvider.maxTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGSPGGunMarkerDataProvider"
}

### GUI.WGSPGGunMarkerDataProvider.relaxTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGSPGGunMarkerDataProvider"
}

### GUI.WGSPGGunMarkerDataProvider.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: GUI.WGSPGGunMarkerDataProvider) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGSPGGunMarkerDataProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: GUI.WGSPGGunMarkerDataProvider) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGSPGGunMarkerDataProvider.serverTickLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGSPGGunMarkerDataProvider"
}

### GUI.WGSPGGunMarkerDataProvider.setRelaxTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRelaxTime(self: GUI.WGSPGGunMarkerDataProvider, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGSPGGunMarkerDataProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRelaxTime(self: GUI.WGSPGGunMarkerDataProvider, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGSPGGunMarkerDataProvider.setupConicDispersion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setupConicDispersion(self: GUI.WGSPGGunMarkerDataProvider, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGSPGGunMarkerDataProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setupConicDispersion(self: GUI.WGSPGGunMarkerDataProvider, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGSPGGunMarkerDataProvider.setupFlatRadialDispersion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setupFlatRadialDispersion(self: GUI.WGSPGGunMarkerDataProvider, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGSPGGunMarkerDataProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setupFlatRadialDispersion(self: GUI.WGSPGGunMarkerDataProvider, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGSPGGunMarkerDataProvider.sizeScaleRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGSPGGunMarkerDataProvider"
}

### GUI.WGSPGGunMarkerDataProvider.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: GUI.WGSPGGunMarkerDataProvider, arg0: Vector3, arg1: Vector3, arg2: Vector3, arg3: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGSPGGunMarkerDataProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: GUI.WGSPGGunMarkerDataProvider, arg0: Vector3, arg1: Vector3, arg2: Vector3, arg3: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGScrollingMinimapGUIComponentAS3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "changeMinimapZoom", 
    "getCenterPosition", 
    "getVisualBound", 
    "mapSize", 
    "setEntryParameters", 
    "setMiniMinimapHighlightProps", 
    "setMinimapCenterEntry"
  ], 
  "bases": [
    "GUI.WGMinimapFlashAS3"
  ]
}

### GUI.WGScrollingMinimapGUIComponentAS3.changeMinimapZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

changeMinimapZoom(self: GUI.WGScrollingMinimapGUIComponentAS3, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGScrollingMinimapGUIComponentAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "changeMinimapZoom(self: GUI.WGScrollingMinimapGUIComponentAS3, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGScrollingMinimapGUIComponentAS3.getCenterPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getCenterPosition(self: GUI.WGScrollingMinimapGUIComponentAS3) -> Vector3


Attributes JSON:
{
  "owner_class": "GUI.WGScrollingMinimapGUIComponentAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getCenterPosition(self: GUI.WGScrollingMinimapGUIComponentAS3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### GUI.WGScrollingMinimapGUIComponentAS3.getVisualBound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVisualBound(self: GUI.WGScrollingMinimapGUIComponentAS3) -> Vector4


Attributes JSON:
{
  "owner_class": "GUI.WGScrollingMinimapGUIComponentAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVisualBound(self: GUI.WGScrollingMinimapGUIComponentAS3) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### GUI.WGScrollingMinimapGUIComponentAS3.mapSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGScrollingMinimapGUIComponentAS3"
}

### GUI.WGScrollingMinimapGUIComponentAS3.setEntryParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setEntryParameters(self: GUI.WGScrollingMinimapGUIComponentAS3, arg0: int, arg1: bool, arg2: int) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGScrollingMinimapGUIComponentAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setEntryParameters(self: GUI.WGScrollingMinimapGUIComponentAS3, arg0: int, arg1: bool, arg2: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGScrollingMinimapGUIComponentAS3.setMiniMinimapHighlightProps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMiniMinimapHighlightProps(self: GUI.WGScrollingMinimapGUIComponentAS3, arg0: unicode, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGScrollingMinimapGUIComponentAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMiniMinimapHighlightProps(self: GUI.WGScrollingMinimapGUIComponentAS3, arg0: unicode, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGScrollingMinimapGUIComponentAS3.setMinimapCenterEntry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMinimapCenterEntry(self: GUI.WGScrollingMinimapGUIComponentAS3, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGScrollingMinimapGUIComponentAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMinimapCenterEntry(self: GUI.WGScrollingMinimapGUIComponentAS3, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGTankIndicatorFlash

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "wg_hullMatProv", 
    "wg_turretMatProv", 
    "wg_turretYawConstraints"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

### GUI.WGTankIndicatorFlash.wg_hullMatProv

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGTankIndicatorFlash"
}

### GUI.WGTankIndicatorFlash.wg_turretMatProv

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGTankIndicatorFlash"
}

### GUI.WGTankIndicatorFlash.wg_turretYawConstraints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGTankIndicatorFlash"
}

### GUI.WGTrajectoryDrawer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "setColors", 
    "setIgnoredIDs", 
    "setParams", 
    "setStrategicMode", 
    "update", 
    "visible"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GUI.WGTrajectoryDrawer.setColors

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setColors(self: GUI.WGTrajectoryDrawer, arg0: Vector4, arg1: Vector4, arg2: Vector4) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGTrajectoryDrawer", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setColors(self: GUI.WGTrajectoryDrawer, arg0: Vector4, arg1: Vector4, arg2: Vector4) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGTrajectoryDrawer.setIgnoredIDs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIgnoredIDs(self: GUI.WGTrajectoryDrawer, arg0: List[int]) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGTrajectoryDrawer", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIgnoredIDs(self: GUI.WGTrajectoryDrawer, arg0: List[int]) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGTrajectoryDrawer.setParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setParams(self: GUI.WGTrajectoryDrawer, arg0: float, arg1: Vector3, arg2: Vector2) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGTrajectoryDrawer", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setParams(self: GUI.WGTrajectoryDrawer, arg0: float, arg1: Vector3, arg2: Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGTrajectoryDrawer.setStrategicMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setStrategicMode(self: GUI.WGTrajectoryDrawer, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGTrajectoryDrawer", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setStrategicMode(self: GUI.WGTrajectoryDrawer, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGTrajectoryDrawer.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: GUI.WGTrajectoryDrawer, arg0: Vector3, arg1: Vector3, arg2: Vector3, arg3: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGTrajectoryDrawer", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: GUI.WGTrajectoryDrawer, arg0: Vector3, arg1: Vector3, arg2: Vector3, arg3: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGTrajectoryDrawer.visible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGTrajectoryDrawer"
}

### GUI.WGUIBackgroundBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addRect", 
    "blendMask", 
    "blurRadius", 
    "enable", 
    "fadeTime", 
    "removeAllRects", 
    "removeRect"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GUI.WGUIBackgroundBlur.addRect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addRect(self: GUI.WGUIBackgroundBlur, arg0: int, arg1: Vector4) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGUIBackgroundBlur", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addRect(self: GUI.WGUIBackgroundBlur, arg0: int, arg1: Vector4) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGUIBackgroundBlur.blendMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGUIBackgroundBlur"
}

### GUI.WGUIBackgroundBlur.blurRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGUIBackgroundBlur"
}

### GUI.WGUIBackgroundBlur.enable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGUIBackgroundBlur"
}

### GUI.WGUIBackgroundBlur.fadeTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGUIBackgroundBlur"
}

### GUI.WGUIBackgroundBlur.removeAllRects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeAllRects(self: GUI.WGUIBackgroundBlur) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGUIBackgroundBlur", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeAllRects(self: GUI.WGUIBackgroundBlur) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGUIBackgroundBlur.removeRect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeRect(self: GUI.WGUIBackgroundBlur, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGUIBackgroundBlur", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeRect(self: GUI.WGUIBackgroundBlur, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGUIOptimizer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getEnable", 
    "registerRect", 
    "setEnable", 
    "unregisterRect", 
    "unregisterRects", 
    "updateRect"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GUI.WGUIOptimizer.getEnable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getEnable(self: GUI.WGUIOptimizer) -> bool


Attributes JSON:
{
  "owner_class": "GUI.WGUIOptimizer", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getEnable(self: GUI.WGUIOptimizer) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.WGUIOptimizer.registerRect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

registerRect(self: GUI.WGUIOptimizer, arg0: int, arg1: Vector4) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGUIOptimizer", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "registerRect(self: GUI.WGUIOptimizer, arg0: int, arg1: Vector4) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGUIOptimizer.setEnable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setEnable(self: GUI.WGUIOptimizer, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGUIOptimizer", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setEnable(self: GUI.WGUIOptimizer, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGUIOptimizer.unregisterRect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

unregisterRect(self: GUI.WGUIOptimizer, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGUIOptimizer", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "unregisterRect(self: GUI.WGUIOptimizer, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGUIOptimizer.unregisterRects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

unregisterRects(self: GUI.WGUIOptimizer) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGUIOptimizer", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "unregisterRects(self: GUI.WGUIOptimizer) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGUIOptimizer.updateRect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

updateRect(self: GUI.WGUIOptimizer, arg0: int, arg1: Vector4) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGUIOptimizer", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "updateRect(self: GUI.WGUIOptimizer, arg0: int, arg1: Vector4) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleCustomizationAnchors

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "addAnchor", 
    "attachMenuToAnchor", 
    "changeAnchorParams", 
    "delAnchor", 
    "displayLine", 
    "displayMenu", 
    "registerInscriptionController", 
    "resetCollisions", 
    "setAnchorShift", 
    "setCollisions", 
    "setInterfaceScale", 
    "setMainView", 
    "setMenuParams", 
    "updateAnchorPositionAndNormal"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GUI.WGVehicleCustomizationAnchors.addAnchor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addAnchor(self: GUI.WGVehicleCustomizationAnchors, position: Vector3, normal: Vector3, bottom: Vector3, size: float, displayObject: _Scaleform.PyGFxDisplayObject, isDisplayed: bool, isAutoScalable: bool = True, isCollidable: bool = False, isActive: bool = True) -> int


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleCustomizationAnchors", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addAnchor(self: GUI.WGVehicleCustomizationAnchors, position: Vector3, normal: Vector3, bottom: Vector3, size: float, displayObject: _Scaleform.PyGFxDisplayObject, isDisplayed: bool, isAutoScalable: bool = True, isCollidable: bool = False, isActive: bool = True) -> int\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleCustomizationAnchors.attachMenuToAnchor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

attachMenuToAnchor(self: GUI.WGVehicleCustomizationAnchors, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleCustomizationAnchors", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "attachMenuToAnchor(self: GUI.WGVehicleCustomizationAnchors, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleCustomizationAnchors.changeAnchorParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

changeAnchorParams(self: GUI.WGVehicleCustomizationAnchors, guid: int, isDisplayed: bool, isAutoScalable: bool, isCollidable: bool, isActive: bool = True) -> bool


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleCustomizationAnchors", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "changeAnchorParams(self: GUI.WGVehicleCustomizationAnchors, guid: int, isDisplayed: bool, isAutoScalable: bool, isCollidable: bool, isActive: bool = True) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleCustomizationAnchors.delAnchor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

delAnchor(self: GUI.WGVehicleCustomizationAnchors, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleCustomizationAnchors", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "delAnchor(self: GUI.WGVehicleCustomizationAnchors, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleCustomizationAnchors.displayLine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

displayLine(self: GUI.WGVehicleCustomizationAnchors, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleCustomizationAnchors", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "displayLine(self: GUI.WGVehicleCustomizationAnchors, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleCustomizationAnchors.displayMenu

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

displayMenu(self: GUI.WGVehicleCustomizationAnchors, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleCustomizationAnchors", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "displayMenu(self: GUI.WGVehicleCustomizationAnchors, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleCustomizationAnchors.registerInscriptionController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

registerInscriptionController(self: GUI.WGVehicleCustomizationAnchors, arg0: _Scaleform.PyGFxDisplayObject, arg1: _Scaleform.PyGFxDisplayObject) -> bool


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleCustomizationAnchors", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "registerInscriptionController(self: GUI.WGVehicleCustomizationAnchors, arg0: _Scaleform.PyGFxDisplayObject, arg1: _Scaleform.PyGFxDisplayObject) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleCustomizationAnchors.resetCollisions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resetCollisions(self: GUI.WGVehicleCustomizationAnchors) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleCustomizationAnchors", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "resetCollisions(self: GUI.WGVehicleCustomizationAnchors) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleCustomizationAnchors.setAnchorShift

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setAnchorShift(self: GUI.WGVehicleCustomizationAnchors, arg0: int, arg1: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleCustomizationAnchors", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setAnchorShift(self: GUI.WGVehicleCustomizationAnchors, arg0: int, arg1: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleCustomizationAnchors.setCollisions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setCollisions(self: GUI.WGVehicleCustomizationAnchors, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleCustomizationAnchors", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setCollisions(self: GUI.WGVehicleCustomizationAnchors, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleCustomizationAnchors.setInterfaceScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setInterfaceScale(self: GUI.WGVehicleCustomizationAnchors, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleCustomizationAnchors", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setInterfaceScale(self: GUI.WGVehicleCustomizationAnchors, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleCustomizationAnchors.setMainView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMainView(self: GUI.WGVehicleCustomizationAnchors, arg0: _Scaleform.PyGFxDisplayObject) -> bool


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleCustomizationAnchors", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMainView(self: GUI.WGVehicleCustomizationAnchors, arg0: _Scaleform.PyGFxDisplayObject) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleCustomizationAnchors.setMenuParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMenuParams(self: GUI.WGVehicleCustomizationAnchors, arg0: _Scaleform.PyGFxDisplayObject, arg1: int, arg2: int, arg3: int, arg4: int) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleCustomizationAnchors", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMenuParams(self: GUI.WGVehicleCustomizationAnchors, arg0: _Scaleform.PyGFxDisplayObject, arg1: int, arg2: int, arg3: int, arg4: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleCustomizationAnchors.updateAnchorPositionAndNormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

updateAnchorPositionAndNormal(self: GUI.WGVehicleCustomizationAnchors, arg0: int, arg1: Vector3, arg2: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleCustomizationAnchors", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "updateAnchorPositionAndNormal(self: GUI.WGVehicleCustomizationAnchors, arg0: int, arg1: Vector3, arg2: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMagneticAimMarkerMatrixProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### GUI.WGVehicleMarkerMP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clamp", 
    "clampMargin", 
    "clipOffset", 
    "constScale", 
    "observer", 
    "scaleRatio", 
    "startScaleAnimation", 
    "target"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### GUI.WGVehicleMarkerMP.clamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkerMP"
}

### GUI.WGVehicleMarkerMP.clampMargin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkerMP"
}

### GUI.WGVehicleMarkerMP.clipOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkerMP"
}

### GUI.WGVehicleMarkerMP.constScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkerMP"
}

### GUI.WGVehicleMarkerMP.observer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkerMP"
}

### GUI.WGVehicleMarkerMP.scaleRatio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkerMP"
}

### GUI.WGVehicleMarkerMP.startScaleAnimation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

startScaleAnimation(self: GUI.WGVehicleMarkerMP, arg0: float, arg1: float, arg2: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleMarkerMP", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "startScaleAnimation(self: GUI.WGVehicleMarkerMP, arg0: float, arg1: float, arg2: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMarkerMP.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkerMP"
}

### GUI.WGVehicleMarkersCanvasFlashAS3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "activeCameraAimOffset", 
    "addMarker", 
    "delMarker", 
    "getAimedAtMarker", 
    "markerInvoke", 
    "markerSetActive", 
    "markerSetBoundCheckEnabled", 
    "markerSetCullPlanarEnabled", 
    "markerSetLocationOffset", 
    "markerSetMarkerObjectInFocus", 
    "markerSetMatrix", 
    "markerSetMinScale", 
    "markerSetRenderInfo", 
    "markerSetSticky", 
    "scaleProperties", 
    "setIsPivotAtCamera", 
    "setMetersLocalization", 
    "stickyMarkerRadiusScale", 
    "updateCameraAimOffset"
  ], 
  "bases": [
    "GUI.Flash"
  ]
}

### GUI.WGVehicleMarkersCanvasFlashAS3.activeCameraAimOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

### GUI.WGVehicleMarkersCanvasFlashAS3.addMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addMarker(self: GUI.WGVehicleMarkersCanvasFlashAS3, matrix: Math.MatrixProvider, flashMovieName: unicode, isActive: bool = False, markerType: int = 0) -> int


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addMarker(self: GUI.WGVehicleMarkersCanvasFlashAS3, matrix: Math.MatrixProvider, flashMovieName: unicode, isActive: bool = False, markerType: int = 0) -> int\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMarkersCanvasFlashAS3.delMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

delMarker(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "delMarker(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMarkersCanvasFlashAS3.getAimedAtMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getAimedAtMarker(self: GUI.WGVehicleMarkersCanvasFlashAS3) -> Optional[int]


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getAimedAtMarker(self: GUI.WGVehicleMarkersCanvasFlashAS3) -> Optional[int]\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMarkersCanvasFlashAS3.markerInvoke

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

markerInvoke(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: BW::ScriptObject) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "markerInvoke(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: BW::ScriptObject) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

markerSetActive(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "markerSetActive(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetBoundCheckEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

markerSetBoundCheckEnabled(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "markerSetBoundCheckEnabled(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetCullPlanarEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

markerSetCullPlanarEnabled(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "markerSetCullPlanarEnabled(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetLocationOffset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

markerSetLocationOffset(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: float, arg2: float, arg3: float, arg4: float, arg5: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "markerSetLocationOffset(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: float, arg2: float, arg3: float, arg4: float, arg5: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetMarkerObjectInFocus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

markerSetMarkerObjectInFocus(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "markerSetMarkerObjectInFocus(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

markerSetMatrix(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: Math.MatrixProvider) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "markerSetMatrix(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: Math.MatrixProvider) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetMinScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

markerSetMinScale(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "markerSetMinScale(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetRenderInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

markerSetRenderInfo(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: float, arg2: Vector4, arg3: Vector4, arg4: float, arg5: Vector2) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "markerSetRenderInfo(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: float, arg2: Vector4, arg3: Vector4, arg4: float, arg5: Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMarkersCanvasFlashAS3.markerSetSticky

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

markerSetSticky(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "markerSetSticky(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: int, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMarkersCanvasFlashAS3.scaleProperties

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

### GUI.WGVehicleMarkersCanvasFlashAS3.setIsPivotAtCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIsPivotAtCamera(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIsPivotAtCamera(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMarkersCanvasFlashAS3.setMetersLocalization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMetersLocalization(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMetersLocalization(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMarkersCanvasFlashAS3.stickyMarkerRadiusScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3"
}

### GUI.WGVehicleMarkersCanvasFlashAS3.updateCameraAimOffset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

updateCameraAimOffset(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: Vector2) -> None


Attributes JSON:
{
  "owner_class": "GUI.WGVehicleMarkersCanvasFlashAS3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "updateCameraAimOffset(self: GUI.WGVehicleMarkersCanvasFlashAS3, arg0: Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.WGVehicleMarkersMatrixProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### GUI.Window

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "maxScroll", 
    "minScroll", 
    "scroll"
  ], 
  "bases": [
    "GUI.Simple"
  ]
}

### GUI.Window.maxScroll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Window"
}

### GUI.Window.minScroll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Window"
}

### GUI.Window.scroll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.Window"
}

### GUI.WorldToClipMP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onlyFront", 
    "target"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### GUI.WorldToClipMP.onlyFront

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WorldToClipMP"
}

### GUI.WorldToClipMP.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GUI.WorldToClipMP"
}

### GUI.WulfFlashComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "GUI.Flash"
  ]
}

### GUI.addRoot

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

addRoot(arg0: object) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "addRoot(arg0: object) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.delRoot

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

delRoot(arg0: object) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "delRoot(arg0: object) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.enableBackgroundBlurFeature

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

enableBackgroundBlurFeature(arg0: int, arg1: bool) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "enableBackgroundBlurFeature(arg0: int, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.enableBlurDirection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

enableBlurDirection(arg0: int, arg1: bool, arg2: bool, arg3: bool, arg4: bool) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "enableBlurDirection(arg0: int, arg1: bool, arg2: bool, arg3: bool, arg4: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.enableMarkerDebugDraw

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

enableMarkerDebugDraw(arg0: bool) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "enableMarkerDebugDraw(arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.handleAxisEvent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

handleAxisEvent(arg0: BW::PyAxisEvent) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "handleAxisEvent(arg0: BW::PyAxisEvent) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.handleKeyEvent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

handleKeyEvent(arg0: BW::PyKeyEvent) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "handleKeyEvent(arg0: BW::PyKeyEvent) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.handleMouseEvent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

handleMouseEvent(arg0: BW::PyMouseEvent) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "handleMouseEvent(arg0: BW::PyMouseEvent) -> bool\n", 
    "kind": "native_callable"
  }
}

### GUI.load

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

(arg0: Union[unicode, ResMgr.DataSection]) -> GUI.Simple


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "(arg0: Union[unicode, ResMgr.DataSection]) -> GUI.Simple\n", 
    "kind": "native_callable"
  }
}

### GUI.mcursor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

mcursor() -> GUI.MouseCursor


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "mcursor() -> GUI.MouseCursor\n", 
    "kind": "native_callable"
  }
}

### GUI.printRoots

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

printRoots() -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "printRoots() -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.reSort

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

reSort() -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "reSort() -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.roots

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

roots() -> list


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "roots() -> list\n", 
    "kind": "native_callable"
  }
}

### GUI.screenResolution

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

screenResolution() -> object


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "screenResolution() -> object\n", 
    "kind": "native_callable"
  }
}

### GUI.setBackgroundBlurApplianceType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setBackgroundBlurApplianceType(arg0: int, arg1: int) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setBackgroundBlurApplianceType(arg0: int, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.setBackgroundBlurType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setBackgroundBlurType(arg0: int, arg1: int) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setBackgroundBlurType(arg0: int, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.setBlurAlphaParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setBlurAlphaParams(arg0: int, arg1: float, arg2: float, arg3: float) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setBlurAlphaParams(arg0: int, arg1: float, arg2: float, arg3: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.setBlurCenter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setBlurCenter(arg0: int, arg1: int, arg2: int) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setBlurCenter(arg0: int, arg1: int, arg2: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.setBlurDispatches

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setBlurDispatches(arg0: int, arg1: int) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setBlurDispatches(arg0: int, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.setBlurIntensity

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setBlurIntensity(arg0: int, arg1: int) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setBlurIntensity(arg0: int, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.setBlurMipsCount

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setBlurMipsCount(arg0: int, arg1: int) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setBlurMipsCount(arg0: int, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.setBlurParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setBlurParams(arg0: int, arg1: int, arg2: int, arg3: int, arg4: int) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setBlurParams(arg0: int, arg1: int, arg2: int, arg3: int, arg4: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.setDragDistance

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setDragDistance(arg0: float) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setDragDistance(arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.setHorizontalBlurAlphas

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setHorizontalBlurAlphas(arg0: int, arg1: float, arg2: float, arg3: float, arg4: float) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setHorizontalBlurAlphas(arg0: int, arg1: float, arg2: float, arg3: float, arg4: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.setHorizontalBlurParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setHorizontalBlurParams(arg0: int, arg1: int, arg2: int, arg3: int, arg4: int) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setHorizontalBlurParams(arg0: int, arg1: int, arg2: int, arg3: int, arg4: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.setRadialApplianceBlurRadius

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setRadialApplianceBlurRadius(arg0: int, arg1: int) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setRadialApplianceBlurRadius(arg0: int, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.setResolutionOverride

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setResolutionOverride(arg0: Vector2) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setResolutionOverride(arg0: Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.setVerticalBlurAlphas

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setVerticalBlurAlphas(arg0: int, arg1: float, arg2: float, arg3: float, arg4: float) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setVerticalBlurAlphas(arg0: int, arg1: float, arg2: float, arg3: float, arg4: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.setVerticalBlurParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setVerticalBlurParams(arg0: int, arg1: int, arg2: int, arg3: int, arg4: int) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setVerticalBlurParams(arg0: int, arg1: int, arg2: int, arg3: int, arg4: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.switchArmorInspectorCursor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

switchArmorInspectorCursor(arg0: bool) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "switchArmorInspectorCursor(arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.syncMousePosition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

syncMousePosition(arg0: float, arg1: float) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "syncMousePosition(arg0: float, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GUI.wg_setGlyphCacheParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

wg_setGlyphCacheParams(numTextures: int = 1, textureWidth: int = 1024, textureHeight: int = 1024, maxSlotHeight: int = 48) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "wg_setGlyphCacheParams(numTextures: int = 1, textureWidth: int = 1024, textureHeight: int = 1024, maxSlotHeight: int = 48) -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- GUI.AABB — DECLARES_PROPERTY → GUI.AABB.absoluteSubspace (Runtime property descriptor)
- GUI.AABB — DECLARES_PROPERTY → GUI.AABB.alwaysDisplayChildren (Runtime property descriptor)
- GUI.AABB — DECLARES_PROPERTY → GUI.AABB.clipSpaceSource (Runtime property descriptor)
- GUI.AABB — DECLARES_PROPERTY → GUI.AABB.clipToBox (Runtime property descriptor)
- GUI.AABB — DECLARES_PROPERTY → GUI.AABB.offsetSubspace (Runtime property descriptor)
- GUI.AABB — DECLARES_PROPERTY → GUI.AABB.source (Runtime property descriptor)
- GUI.AABB — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.Attachment — DECLARES_PROPERTY → GUI.Attachment.component (Runtime property descriptor)
- GUI.Attachment — DECLARES_PROPERTY → GUI.Attachment.faceCamera (Runtime property descriptor)
- GUI.Attachment — INHERITS → BigWorld.PyAttachment (Runtime class __bases__)
- GUI.ClipShader — DECLARES_METHOD → GUI.ClipShader.reset (Runtime class dictionary)
- GUI.ClipShader — DECLARES_PROPERTY → GUI.ClipShader.currentValue (Runtime property descriptor)
- GUI.ClipShader — DECLARES_PROPERTY → GUI.ClipShader.delay (Runtime property descriptor)
- GUI.ClipShader — DECLARES_PROPERTY → GUI.ClipShader.dynElement (Runtime property descriptor)
- GUI.ClipShader — DECLARES_PROPERTY → GUI.ClipShader.dynValue (Runtime property descriptor)
- GUI.ClipShader — DECLARES_PROPERTY → GUI.ClipShader.mode (Runtime property descriptor)
- GUI.ClipShader — DECLARES_PROPERTY → GUI.ClipShader.slant (Runtime property descriptor)
- GUI.ClipShader — DECLARES_PROPERTY → GUI.ClipShader.speed (Runtime property descriptor)
- GUI.ClipShader — DECLARES_PROPERTY → GUI.ClipShader.value (Runtime property descriptor)
- GUI.ClipShader — INHERITS → GUI.GUIShader (Runtime class __bases__)
- GUI.ColourShader — DECLARES_METHOD → GUI.ColourShader.reset (Runtime class dictionary)
- GUI.ColourShader — DECLARES_PROPERTY → GUI.ColourShader.colourProvider (Runtime property descriptor)
- GUI.ColourShader — DECLARES_PROPERTY → GUI.ColourShader.currentValue (Runtime property descriptor)
- GUI.ColourShader — DECLARES_PROPERTY → GUI.ColourShader.end (Runtime property descriptor)
- GUI.ColourShader — DECLARES_PROPERTY → GUI.ColourShader.middle (Runtime property descriptor)
- GUI.ColourShader — DECLARES_PROPERTY → GUI.ColourShader.start (Runtime property descriptor)
- GUI.ColourShader — DECLARES_PROPERTY → GUI.ColourShader.value (Runtime property descriptor)
- GUI.ColourShader — INHERITS → GUI.GUIShader (Runtime class __bases__)
- GUI.FlashText — DECLARES_METHOD → GUI.FlashText.reset (Runtime class dictionary)
- GUI.FlashText — DECLARES_METHOD → GUI.FlashText.stringDimensions (Runtime class dictionary)
- GUI.FlashText — DECLARES_METHOD → GUI.FlashText.stringWidth (Runtime class dictionary)
- GUI.FlashText — DECLARES_PROPERTY → GUI.FlashText.explicitSize (Runtime property descriptor)
- GUI.FlashText — DECLARES_PROPERTY → GUI.FlashText.font (Runtime property descriptor)
- GUI.FlashText — DECLARES_PROPERTY → GUI.FlashText.fontSize (Runtime property descriptor)
- GUI.FlashText — DECLARES_PROPERTY → GUI.FlashText.multiline (Runtime property descriptor)
- GUI.FlashText — DECLARES_PROPERTY → GUI.FlashText.text (Runtime property descriptor)
- GUI.FlashText — DECLARES_PROPERTY → GUI.FlashText.underline (Runtime property descriptor)
- GUI.FlashText — DECLARES_PROPERTY → GUI.FlashText.wordWrap (Runtime property descriptor)
- GUI.FlashText — INHERITS → GUI.Simple (Runtime class __bases__)
- GUI.Flash — DECLARES_PROPERTY → GUI.Flash.movie (Runtime property descriptor)
- GUI.Flash — DECLARES_PROPERTY → GUI.Flash.moviePath (Runtime property descriptor)
- GUI.Flash — DECLARES_PROPERTY → GUI.Flash.wg_inputKeyMode (Runtime property descriptor)
- GUI.Flash — INHERITS → GUI.Simple (Runtime class __bases__)
- GUI.Frame2 — INHERITS → GUI.Simple (Runtime class __bases__)
- GUI.GUIComponentColour — DECLARES_METHOD → GUI.GUIComponentColour.cross2D (Runtime class dictionary)
- GUI.GUIComponentColour — DECLARES_METHOD → GUI.GUIComponentColour.distSqrTo (Runtime class dictionary)
- GUI.GUIComponentColour — DECLARES_METHOD → GUI.GUIComponentColour.distTo (Runtime class dictionary)
- GUI.GUIComponentColour — DECLARES_METHOD → GUI.GUIComponentColour.dot (Runtime class dictionary)
- GUI.GUIComponentColour — DECLARES_METHOD → GUI.GUIComponentColour.flatDistSqrTo (Runtime class dictionary)
- GUI.GUIComponentColour — DECLARES_METHOD → GUI.GUIComponentColour.flatDistTo (Runtime class dictionary)
- GUI.GUIComponentColour — DECLARES_METHOD → GUI.GUIComponentColour.getVector (Runtime class dictionary)
- GUI.GUIComponentColour — DECLARES_METHOD → GUI.GUIComponentColour.isFinite (Runtime class dictionary)
- GUI.GUIComponentColour — DECLARES_METHOD → GUI.GUIComponentColour.list (Runtime class dictionary)
- GUI.GUIComponentColour — DECLARES_METHOD → GUI.GUIComponentColour.normalise (Runtime class dictionary)
- GUI.GUIComponentColour — DECLARES_METHOD → GUI.GUIComponentColour.scale (Runtime class dictionary)
- GUI.GUIComponentColour — DECLARES_METHOD → GUI.GUIComponentColour.set (Runtime class dictionary)
- GUI.GUIComponentColour — DECLARES_METHOD → GUI.GUIComponentColour.setPitchYaw (Runtime class dictionary)
- GUI.GUIComponentColour — DECLARES_METHOD → GUI.GUIComponentColour.setVector (Runtime class dictionary)
- GUI.GUIComponentColour — DECLARES_METHOD → GUI.GUIComponentColour.tuple (Runtime class dictionary)
- GUI.GUIComponentColour — DECLARES_PROPERTY → GUI.GUIComponentColour.isReference (Runtime property descriptor)
- GUI.GUIComponentColour — DECLARES_PROPERTY → GUI.GUIComponentColour.length (Runtime property descriptor)
- GUI.GUIComponentColour — DECLARES_PROPERTY → GUI.GUIComponentColour.lengthSquared (Runtime property descriptor)
- GUI.GUIComponentColour — DECLARES_PROPERTY → GUI.GUIComponentColour.w (Runtime property descriptor)
- GUI.GUIComponentColour — DECLARES_PROPERTY → GUI.GUIComponentColour.x (Runtime property descriptor)
- GUI.GUIComponentColour — DECLARES_PROPERTY → GUI.GUIComponentColour.y (Runtime property descriptor)
- GUI.GUIComponentColour — DECLARES_PROPERTY → GUI.GUIComponentColour.z (Runtime property descriptor)
- GUI.GUIComponentColour — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.angle (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.cross2D (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.distSqrTo (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.distTo (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.dot (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.flatDistSqrTo (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.flatDistTo (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.getVector (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.isFinite (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.isZero (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.list (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.normalise (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.scale (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.set (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.setPitchYaw (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.setVector (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.signedAngle (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_METHOD → GUI.GUIComponentPosition.tuple (Runtime class dictionary)
- GUI.GUIComponentPosition — DECLARES_PROPERTY → GUI.GUIComponentPosition.isReference (Runtime property descriptor)
- GUI.GUIComponentPosition — DECLARES_PROPERTY → GUI.GUIComponentPosition.length (Runtime property descriptor)
- GUI.GUIComponentPosition — DECLARES_PROPERTY → GUI.GUIComponentPosition.lengthSquared (Runtime property descriptor)
- GUI.GUIComponentPosition — DECLARES_PROPERTY → GUI.GUIComponentPosition.pitch (Runtime property descriptor)
- GUI.GUIComponentPosition — DECLARES_PROPERTY → GUI.GUIComponentPosition.x (Runtime property descriptor)
- GUI.GUIComponentPosition — DECLARES_PROPERTY → GUI.GUIComponentPosition.y (Runtime property descriptor)
- GUI.GUIComponentPosition — DECLARES_PROPERTY → GUI.GUIComponentPosition.yaw (Runtime property descriptor)
- GUI.GUIComponentPosition — DECLARES_PROPERTY → GUI.GUIComponentPosition.z (Runtime property descriptor)
- GUI.GUIComponentPosition — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.GUIComponentSize — DECLARES_METHOD → GUI.GUIComponentSize.angle (Runtime class dictionary)
- GUI.GUIComponentSize — DECLARES_METHOD → GUI.GUIComponentSize.cross2D (Runtime class dictionary)
- GUI.GUIComponentSize — DECLARES_METHOD → GUI.GUIComponentSize.distSqrTo (Runtime class dictionary)
- GUI.GUIComponentSize — DECLARES_METHOD → GUI.GUIComponentSize.distTo (Runtime class dictionary)
- GUI.GUIComponentSize — DECLARES_METHOD → GUI.GUIComponentSize.dot (Runtime class dictionary)
- GUI.GUIComponentSize — DECLARES_METHOD → GUI.GUIComponentSize.flatDistSqrTo (Runtime class dictionary)
- GUI.GUIComponentSize — DECLARES_METHOD → GUI.GUIComponentSize.flatDistTo (Runtime class dictionary)
- GUI.GUIComponentSize — DECLARES_METHOD → GUI.GUIComponentSize.getVector (Runtime class dictionary)
- GUI.GUIComponentSize — DECLARES_METHOD → GUI.GUIComponentSize.isFinite (Runtime class dictionary)
- GUI.GUIComponentSize — DECLARES_METHOD → GUI.GUIComponentSize.list (Runtime class dictionary)
- GUI.GUIComponentSize — DECLARES_METHOD → GUI.GUIComponentSize.normalise (Runtime class dictionary)
- GUI.GUIComponentSize — DECLARES_METHOD → GUI.GUIComponentSize.scale (Runtime class dictionary)
- GUI.GUIComponentSize — DECLARES_METHOD → GUI.GUIComponentSize.set (Runtime class dictionary)
- GUI.GUIComponentSize — DECLARES_METHOD → GUI.GUIComponentSize.setPitchYaw (Runtime class dictionary)
- GUI.GUIComponentSize — DECLARES_METHOD → GUI.GUIComponentSize.setVector (Runtime class dictionary)
- GUI.GUIComponentSize — DECLARES_METHOD → GUI.GUIComponentSize.signedAngle (Runtime class dictionary)
- GUI.GUIComponentSize — DECLARES_METHOD → GUI.GUIComponentSize.tuple (Runtime class dictionary)
- GUI.GUIComponentSize — DECLARES_PROPERTY → GUI.GUIComponentSize.isReference (Runtime property descriptor)
- GUI.GUIComponentSize — DECLARES_PROPERTY → GUI.GUIComponentSize.length (Runtime property descriptor)
- GUI.GUIComponentSize — DECLARES_PROPERTY → GUI.GUIComponentSize.lengthSquared (Runtime property descriptor)
- GUI.GUIComponentSize — DECLARES_PROPERTY → GUI.GUIComponentSize.x (Runtime property descriptor)
- GUI.GUIComponentSize — DECLARES_PROPERTY → GUI.GUIComponentSize.y (Runtime property descriptor)
- GUI.GUIComponentSize — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.GUIShader — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.InputCursor — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.MatrixShader — DECLARES_METHOD → GUI.MatrixShader.reset (Runtime class dictionary)
- GUI.MatrixShader — DECLARES_PROPERTY → GUI.MatrixShader.blend (Runtime property descriptor)
- GUI.MatrixShader — DECLARES_PROPERTY → GUI.MatrixShader.eta (Runtime property descriptor)
- GUI.MatrixShader — DECLARES_PROPERTY → GUI.MatrixShader.target (Runtime property descriptor)
- GUI.MatrixShader — DECLARES_PROPERTY → GUI.MatrixShader.wg_targetUpdating (Runtime property descriptor)
- GUI.MatrixShader — INHERITS → GUI.GUIShader (Runtime class __bases__)
- GUI.MouseCursor — DECLARES_PROPERTY → GUI.MouseCursor.active (Runtime property descriptor)
- GUI.MouseCursor — DECLARES_PROPERTY → GUI.MouseCursor.clipped (Runtime property descriptor)
- GUI.MouseCursor — DECLARES_PROPERTY → GUI.MouseCursor.dynamic (Runtime property descriptor)
- GUI.MouseCursor — DECLARES_PROPERTY → GUI.MouseCursor.hotSpot (Runtime property descriptor)
- GUI.MouseCursor — DECLARES_PROPERTY → GUI.MouseCursor.inFocus (Runtime property descriptor)
- GUI.MouseCursor — DECLARES_PROPERTY → GUI.MouseCursor.inWindow (Runtime property descriptor)
- GUI.MouseCursor — DECLARES_PROPERTY → GUI.MouseCursor.position (Runtime property descriptor)
- GUI.MouseCursor — DECLARES_PROPERTY → GUI.MouseCursor.shape (Runtime property descriptor)
- GUI.MouseCursor — DECLARES_PROPERTY → GUI.MouseCursor.visible (Runtime property descriptor)
- GUI.MouseCursor — INHERITS → GUI.InputCursor (Runtime class __bases__)
- GUI.SimpleGUI — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.Simple — DECLARES_METHOD → GUI.Simple.addChild (Runtime class dictionary)
- GUI.Simple — DECLARES_METHOD → GUI.Simple.addShader (Runtime class dictionary)
- GUI.Simple — DECLARES_METHOD → GUI.Simple.delChild (Runtime class dictionary)
- GUI.Simple — DECLARES_METHOD → GUI.Simple.delShader (Runtime class dictionary)
- GUI.Simple — DECLARES_METHOD → GUI.Simple.handleAxisEvent (Runtime class dictionary)
- GUI.Simple — DECLARES_METHOD → GUI.Simple.handleKeyEvent (Runtime class dictionary)
- GUI.Simple — DECLARES_METHOD → GUI.Simple.handleMouseEvent (Runtime class dictionary)
- GUI.Simple — DECLARES_METHOD → GUI.Simple.hasChild (Runtime class dictionary)
- GUI.Simple — DECLARES_METHOD → GUI.Simple.hitTest (Runtime class dictionary)
- GUI.Simple — DECLARES_METHOD → GUI.Simple.localToScreen (Runtime class dictionary)
- GUI.Simple — DECLARES_METHOD → GUI.Simple.reSort (Runtime class dictionary)
- GUI.Simple — DECLARES_METHOD → GUI.Simple.save (Runtime class dictionary)
- GUI.Simple — DECLARES_METHOD → GUI.Simple.screenToLocal (Runtime class dictionary)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.angle (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.children (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.colour (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.crossFocus (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.dragFocus (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.drawWithRestrictedViewPort (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.dropFocus (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.filterType (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.flip (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.focus (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.height (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.heightMode (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.heightRelative (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.horizontalAnchor (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.horizontalPositionMode (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.materialFX (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.mouseButtonFocus (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.moveFocus (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.parent (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.pixelSnap (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.position (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.script (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.shaders (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.size (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.textureName (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.tileHeight (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.tileWidth (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.tiled (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.verticalAnchor (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.verticalPositionMode (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.visible (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.visibleInAppFocusOnly (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.width (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.widthMode (Runtime property descriptor)
- GUI.Simple — DECLARES_PROPERTY → GUI.Simple.widthRelative (Runtime property descriptor)
- GUI.Simple — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.Text — DECLARES_METHOD → GUI.Text.reset (Runtime class dictionary)
- GUI.Text — DECLARES_METHOD → GUI.Text.stringDimensions (Runtime class dictionary)
- GUI.Text — DECLARES_METHOD → GUI.Text.stringWidth (Runtime class dictionary)
- GUI.Text — DECLARES_PROPERTY → GUI.Text.colourFormatting (Runtime property descriptor)
- GUI.Text — DECLARES_PROPERTY → GUI.Text.explicitSize (Runtime property descriptor)
- GUI.Text — DECLARES_PROPERTY → GUI.Text.font (Runtime property descriptor)
- GUI.Text — DECLARES_PROPERTY → GUI.Text.multiline (Runtime property descriptor)
- GUI.Text — DECLARES_PROPERTY → GUI.Text.text (Runtime property descriptor)
- GUI.Text — INHERITS → GUI.Simple (Runtime class __bases__)
- GUI.WGAbstractGunMarkerDataProvider — DECLARES_METHOD → GUI.WGAbstractGunMarkerDataProvider.setStartSizes (Runtime class dictionary)
- GUI.WGAbstractGunMarkerDataProvider — DECLARES_METHOD → GUI.WGAbstractGunMarkerDataProvider.updateSizes (Runtime class dictionary)
- GUI.WGAbstractGunMarkerDataProvider — DECLARES_PROPERTY → GUI.WGAbstractGunMarkerDataProvider.positionMatrixProvider (Runtime property descriptor)
- GUI.WGAbstractGunMarkerDataProvider — DECLARES_PROPERTY → GUI.WGAbstractGunMarkerDataProvider.sizeConstraint (Runtime property descriptor)
- GUI.WGAbstractGunMarkerDataProvider — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WGAimFlash — DECLARES_METHOD → GUI.WGAimFlash.updateMarkerPos (Runtime class dictionary)
- GUI.WGAimFlash — INHERITS → GUI.Flash (Runtime class __bases__)
- GUI.WGBinoculars — DECLARES_METHOD → GUI.WGBinoculars.getEnabled (Runtime class dictionary)
- GUI.WGBinoculars — DECLARES_METHOD → GUI.WGBinoculars.resetTextures (Runtime class dictionary)
- GUI.WGBinoculars — DECLARES_METHOD → GUI.WGBinoculars.setBackgroundTexture (Runtime class dictionary)
- GUI.WGBinoculars — DECLARES_METHOD → GUI.WGBinoculars.setColorGradingTexture (Runtime class dictionary)
- GUI.WGBinoculars — DECLARES_METHOD → GUI.WGBinoculars.setDistortionTexture (Runtime class dictionary)
- GUI.WGBinoculars — DECLARES_METHOD → GUI.WGBinoculars.setEnableLensEffects (Runtime class dictionary)
- GUI.WGBinoculars — DECLARES_METHOD → GUI.WGBinoculars.setEnabled (Runtime class dictionary)
- GUI.WGBinoculars — DECLARES_METHOD → GUI.WGBinoculars.setMaskCenter (Runtime class dictionary)
- GUI.WGBinoculars — DECLARES_METHOD → GUI.WGBinoculars.setParams (Runtime class dictionary)
- GUI.WGBinoculars — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WGCrosshairFlash — DECLARES_METHOD → GUI.WGCrosshairFlash.clearDataProvider (Runtime class dictionary)
- GUI.WGCrosshairFlash — DECLARES_METHOD → GUI.WGCrosshairFlash.setDataProvider (Runtime class dictionary)
- GUI.WGCrosshairFlash — INHERITS → GUI.Flash (Runtime class __bases__)
- GUI.WGDirectionIndicatorFlash — DECLARES_PROPERTY → GUI.WGDirectionIndicatorFlash.position3D (Runtime property descriptor)
- GUI.WGDirectionIndicatorFlash — DECLARES_PROPERTY → GUI.WGDirectionIndicatorFlash.relativeRadius (Runtime property descriptor)
- GUI.WGDirectionIndicatorFlash — DECLARES_PROPERTY → GUI.WGDirectionIndicatorFlash.showAlways (Runtime property descriptor)
- GUI.WGDirectionIndicatorFlash — INHERITS → GUI.Flash (Runtime class __bases__)
- GUI.WGGunMarkerDataProvider — INHERITS → GUI.WGAbstractGunMarkerDataProvider (Runtime class __bases__)
- GUI.WGHangarVehicleMarker — DECLARES_METHOD → GUI.WGHangarVehicleMarker.markerSetActive (Runtime class dictionary)
- GUI.WGHangarVehicleMarker — DECLARES_METHOD → GUI.WGHangarVehicleMarker.setMarker (Runtime class dictionary)
- GUI.WGHangarVehicleMarker — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WGHitIndicatorFlash — DECLARES_METHOD → GUI.WGHitIndicatorFlash.invoke (Runtime class dictionary)
- GUI.WGHitIndicatorFlash — DECLARES_METHOD → GUI.WGHitIndicatorFlash.offsetRotationElementsInDegree (Runtime class dictionary)
- GUI.WGHitIndicatorFlash — DECLARES_METHOD → GUI.WGHitIndicatorFlash.setGlobalYaw (Runtime class dictionary)
- GUI.WGHitIndicatorFlash — DECLARES_PROPERTY → GUI.WGHitIndicatorFlash.useInvertCameraView (Runtime property descriptor)
- GUI.WGHitIndicatorFlash — INHERITS → GUI.Flash (Runtime class __bases__)
- GUI.WGMarkerPositionController — DECLARES_METHOD → GUI.WGMarkerPositionController.add (Runtime class dictionary)
- GUI.WGMarkerPositionController — DECLARES_METHOD → GUI.WGMarkerPositionController.clear (Runtime class dictionary)
- GUI.WGMarkerPositionController — DECLARES_METHOD → GUI.WGMarkerPositionController.remove (Runtime class dictionary)
- GUI.WGMarkerPositionController — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WGMinimapFlashAS3 — DECLARES_METHOD → GUI.WGMinimapFlashAS3.addEntry (Runtime class dictionary)
- GUI.WGMinimapFlashAS3 — DECLARES_METHOD → GUI.WGMinimapFlashAS3.delEntry (Runtime class dictionary)
- GUI.WGMinimapFlashAS3 — DECLARES_METHOD → GUI.WGMinimapFlashAS3.entryInvoke (Runtime class dictionary)
- GUI.WGMinimapFlashAS3 — DECLARES_METHOD → GUI.WGMinimapFlashAS3.entrySetActive (Runtime class dictionary)
- GUI.WGMinimapFlashAS3 — DECLARES_METHOD → GUI.WGMinimapFlashAS3.entrySetMatrix (Runtime class dictionary)
- GUI.WGMinimapFlashAS3 — DECLARES_METHOD → GUI.WGMinimapFlashAS3.moveEntry (Runtime class dictionary)
- GUI.WGMinimapFlashAS3 — DECLARES_METHOD → GUI.WGMinimapFlashAS3.setArenaBB (Runtime class dictionary)
- GUI.WGMinimapFlashAS3 — DECLARES_METHOD → GUI.WGMinimapFlashAS3.setBackground (Runtime class dictionary)
- GUI.WGMinimapFlashAS3 — DECLARES_PROPERTY → GUI.WGMinimapFlashAS3.mapSize (Runtime property descriptor)
- GUI.WGMinimapFlashAS3 — INHERITS → GUI.Flash (Runtime class __bases__)
- GUI.WGPredictionIndicatorFlash — DECLARES_METHOD → GUI.WGPredictionIndicatorFlash.invoke (Runtime class dictionary)
- GUI.WGPredictionIndicatorFlash — DECLARES_METHOD → GUI.WGPredictionIndicatorFlash.setGlobalYaw (Runtime class dictionary)
- GUI.WGPredictionIndicatorFlash — DECLARES_PROPERTY → GUI.WGPredictionIndicatorFlash.useInvertCameraView (Runtime property descriptor)
- GUI.WGPredictionIndicatorFlash — INHERITS → GUI.Flash (Runtime class __bases__)
- GUI.WGPveMinimapGUIComponentAS3 — DECLARES_METHOD → GUI.WGPveMinimapGUIComponentAS3.setAnimationParameters (Runtime class dictionary)
- GUI.WGPveMinimapGUIComponentAS3 — DECLARES_METHOD → GUI.WGPveMinimapGUIComponentAS3.setMinimapCenterEntry (Runtime class dictionary)
- GUI.WGPveMinimapGUIComponentAS3 — DECLARES_METHOD → GUI.WGPveMinimapGUIComponentAS3.setVisibleRect (Runtime class dictionary)
- GUI.WGPveMinimapGUIComponentAS3 — DECLARES_METHOD → GUI.WGPveMinimapGUIComponentAS3.setZoom (Runtime class dictionary)
- GUI.WGPveMinimapGUIComponentAS3 — INHERITS → GUI.WGMinimapFlashAS3 (Runtime class __bases__)
- GUI.WGSPGCrosshairFlash — DECLARES_METHOD → GUI.WGSPGCrosshairFlash.clearDataProvider (Runtime class dictionary)
- GUI.WGSPGCrosshairFlash — DECLARES_METHOD → GUI.WGSPGCrosshairFlash.setDataProvider (Runtime class dictionary)
- GUI.WGSPGCrosshairFlash — DECLARES_METHOD → GUI.WGSPGCrosshairFlash.setPointsBaseScale (Runtime class dictionary)
- GUI.WGSPGCrosshairFlash — INHERITS → GUI.Flash (Runtime class __bases__)
- GUI.WGSPGGunMarkerDataProvider — DECLARES_METHOD → GUI.WGSPGGunMarkerDataProvider.getPointsInside (Runtime class dictionary)
- GUI.WGSPGGunMarkerDataProvider — DECLARES_METHOD → GUI.WGSPGGunMarkerDataProvider.reset (Runtime class dictionary)
- GUI.WGSPGGunMarkerDataProvider — DECLARES_METHOD → GUI.WGSPGGunMarkerDataProvider.setRelaxTime (Runtime class dictionary)
- GUI.WGSPGGunMarkerDataProvider — DECLARES_METHOD → GUI.WGSPGGunMarkerDataProvider.setupConicDispersion (Runtime class dictionary)
- GUI.WGSPGGunMarkerDataProvider — DECLARES_METHOD → GUI.WGSPGGunMarkerDataProvider.setupFlatRadialDispersion (Runtime class dictionary)
- GUI.WGSPGGunMarkerDataProvider — DECLARES_METHOD → GUI.WGSPGGunMarkerDataProvider.update (Runtime class dictionary)
- GUI.WGSPGGunMarkerDataProvider — DECLARES_PROPERTY → GUI.WGSPGGunMarkerDataProvider.enableSmoothFiltering (Runtime property descriptor)
- GUI.WGSPGGunMarkerDataProvider — DECLARES_PROPERTY → GUI.WGSPGGunMarkerDataProvider.maxTime (Runtime property descriptor)
- GUI.WGSPGGunMarkerDataProvider — DECLARES_PROPERTY → GUI.WGSPGGunMarkerDataProvider.relaxTime (Runtime property descriptor)
- GUI.WGSPGGunMarkerDataProvider — DECLARES_PROPERTY → GUI.WGSPGGunMarkerDataProvider.serverTickLength (Runtime property descriptor)
- GUI.WGSPGGunMarkerDataProvider — DECLARES_PROPERTY → GUI.WGSPGGunMarkerDataProvider.sizeScaleRate (Runtime property descriptor)
- GUI.WGSPGGunMarkerDataProvider — INHERITS → GUI.WGAbstractGunMarkerDataProvider (Runtime class __bases__)
- GUI.WGScrollingMinimapGUIComponentAS3 — DECLARES_METHOD → GUI.WGScrollingMinimapGUIComponentAS3.changeMinimapZoom (Runtime class dictionary)
- GUI.WGScrollingMinimapGUIComponentAS3 — DECLARES_METHOD → GUI.WGScrollingMinimapGUIComponentAS3.getCenterPosition (Runtime class dictionary)
- GUI.WGScrollingMinimapGUIComponentAS3 — DECLARES_METHOD → GUI.WGScrollingMinimapGUIComponentAS3.getVisualBound (Runtime class dictionary)
- GUI.WGScrollingMinimapGUIComponentAS3 — DECLARES_METHOD → GUI.WGScrollingMinimapGUIComponentAS3.setEntryParameters (Runtime class dictionary)
- GUI.WGScrollingMinimapGUIComponentAS3 — DECLARES_METHOD → GUI.WGScrollingMinimapGUIComponentAS3.setMiniMinimapHighlightProps (Runtime class dictionary)
- GUI.WGScrollingMinimapGUIComponentAS3 — DECLARES_METHOD → GUI.WGScrollingMinimapGUIComponentAS3.setMinimapCenterEntry (Runtime class dictionary)
- GUI.WGScrollingMinimapGUIComponentAS3 — DECLARES_PROPERTY → GUI.WGScrollingMinimapGUIComponentAS3.mapSize (Runtime property descriptor)
- GUI.WGScrollingMinimapGUIComponentAS3 — INHERITS → GUI.WGMinimapFlashAS3 (Runtime class __bases__)
- GUI.WGTankIndicatorFlash — DECLARES_PROPERTY → GUI.WGTankIndicatorFlash.wg_hullMatProv (Runtime property descriptor)
- GUI.WGTankIndicatorFlash — DECLARES_PROPERTY → GUI.WGTankIndicatorFlash.wg_turretMatProv (Runtime property descriptor)
- GUI.WGTankIndicatorFlash — DECLARES_PROPERTY → GUI.WGTankIndicatorFlash.wg_turretYawConstraints (Runtime property descriptor)
- GUI.WGTankIndicatorFlash — INHERITS → GUI.Flash (Runtime class __bases__)
- GUI.WGTrajectoryDrawer — DECLARES_METHOD → GUI.WGTrajectoryDrawer.setColors (Runtime class dictionary)
- GUI.WGTrajectoryDrawer — DECLARES_METHOD → GUI.WGTrajectoryDrawer.setIgnoredIDs (Runtime class dictionary)
- GUI.WGTrajectoryDrawer — DECLARES_METHOD → GUI.WGTrajectoryDrawer.setParams (Runtime class dictionary)
- GUI.WGTrajectoryDrawer — DECLARES_METHOD → GUI.WGTrajectoryDrawer.setStrategicMode (Runtime class dictionary)
- GUI.WGTrajectoryDrawer — DECLARES_METHOD → GUI.WGTrajectoryDrawer.update (Runtime class dictionary)
- GUI.WGTrajectoryDrawer — DECLARES_PROPERTY → GUI.WGTrajectoryDrawer.visible (Runtime property descriptor)
- GUI.WGTrajectoryDrawer — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WGUIBackgroundBlur — DECLARES_METHOD → GUI.WGUIBackgroundBlur.addRect (Runtime class dictionary)
- GUI.WGUIBackgroundBlur — DECLARES_METHOD → GUI.WGUIBackgroundBlur.removeAllRects (Runtime class dictionary)
- GUI.WGUIBackgroundBlur — DECLARES_METHOD → GUI.WGUIBackgroundBlur.removeRect (Runtime class dictionary)
- GUI.WGUIBackgroundBlur — DECLARES_PROPERTY → GUI.WGUIBackgroundBlur.blendMask (Runtime property descriptor)
- GUI.WGUIBackgroundBlur — DECLARES_PROPERTY → GUI.WGUIBackgroundBlur.blurRadius (Runtime property descriptor)
- GUI.WGUIBackgroundBlur — DECLARES_PROPERTY → GUI.WGUIBackgroundBlur.enable (Runtime property descriptor)
- GUI.WGUIBackgroundBlur — DECLARES_PROPERTY → GUI.WGUIBackgroundBlur.fadeTime (Runtime property descriptor)
- GUI.WGUIBackgroundBlur — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WGUIOptimizer — DECLARES_METHOD → GUI.WGUIOptimizer.getEnable (Runtime class dictionary)
- GUI.WGUIOptimizer — DECLARES_METHOD → GUI.WGUIOptimizer.registerRect (Runtime class dictionary)
- GUI.WGUIOptimizer — DECLARES_METHOD → GUI.WGUIOptimizer.setEnable (Runtime class dictionary)
- GUI.WGUIOptimizer — DECLARES_METHOD → GUI.WGUIOptimizer.unregisterRect (Runtime class dictionary)
- GUI.WGUIOptimizer — DECLARES_METHOD → GUI.WGUIOptimizer.unregisterRects (Runtime class dictionary)
- GUI.WGUIOptimizer — DECLARES_METHOD → GUI.WGUIOptimizer.updateRect (Runtime class dictionary)
- GUI.WGUIOptimizer — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WGVehicleCustomizationAnchors — DECLARES_METHOD → GUI.WGVehicleCustomizationAnchors.addAnchor (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors — DECLARES_METHOD → GUI.WGVehicleCustomizationAnchors.attachMenuToAnchor (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors — DECLARES_METHOD → GUI.WGVehicleCustomizationAnchors.changeAnchorParams (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors — DECLARES_METHOD → GUI.WGVehicleCustomizationAnchors.delAnchor (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors — DECLARES_METHOD → GUI.WGVehicleCustomizationAnchors.displayLine (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors — DECLARES_METHOD → GUI.WGVehicleCustomizationAnchors.displayMenu (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors — DECLARES_METHOD → GUI.WGVehicleCustomizationAnchors.registerInscriptionController (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors — DECLARES_METHOD → GUI.WGVehicleCustomizationAnchors.resetCollisions (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors — DECLARES_METHOD → GUI.WGVehicleCustomizationAnchors.setAnchorShift (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors — DECLARES_METHOD → GUI.WGVehicleCustomizationAnchors.setCollisions (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors — DECLARES_METHOD → GUI.WGVehicleCustomizationAnchors.setInterfaceScale (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors — DECLARES_METHOD → GUI.WGVehicleCustomizationAnchors.setMainView (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors — DECLARES_METHOD → GUI.WGVehicleCustomizationAnchors.setMenuParams (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors — DECLARES_METHOD → GUI.WGVehicleCustomizationAnchors.updateAnchorPositionAndNormal (Runtime class dictionary)
- GUI.WGVehicleCustomizationAnchors — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GUI.WGVehicleMagneticAimMarkerMatrixProvider — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- GUI.WGVehicleMarkerMP — DECLARES_METHOD → GUI.WGVehicleMarkerMP.startScaleAnimation (Runtime class dictionary)
- GUI.WGVehicleMarkerMP — DECLARES_PROPERTY → GUI.WGVehicleMarkerMP.clamp (Runtime property descriptor)
- GUI.WGVehicleMarkerMP — DECLARES_PROPERTY → GUI.WGVehicleMarkerMP.clampMargin (Runtime property descriptor)
- GUI.WGVehicleMarkerMP — DECLARES_PROPERTY → GUI.WGVehicleMarkerMP.clipOffset (Runtime property descriptor)
- GUI.WGVehicleMarkerMP — DECLARES_PROPERTY → GUI.WGVehicleMarkerMP.constScale (Runtime property descriptor)
- GUI.WGVehicleMarkerMP — DECLARES_PROPERTY → GUI.WGVehicleMarkerMP.observer (Runtime property descriptor)
- GUI.WGVehicleMarkerMP — DECLARES_PROPERTY → GUI.WGVehicleMarkerMP.scaleRatio (Runtime property descriptor)
- GUI.WGVehicleMarkerMP — DECLARES_PROPERTY → GUI.WGVehicleMarkerMP.target (Runtime property descriptor)
- GUI.WGVehicleMarkerMP — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_METHOD → GUI.WGVehicleMarkersCanvasFlashAS3.addMarker (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_METHOD → GUI.WGVehicleMarkersCanvasFlashAS3.delMarker (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_METHOD → GUI.WGVehicleMarkersCanvasFlashAS3.getAimedAtMarker (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_METHOD → GUI.WGVehicleMarkersCanvasFlashAS3.markerInvoke (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_METHOD → GUI.WGVehicleMarkersCanvasFlashAS3.markerSetActive (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_METHOD → GUI.WGVehicleMarkersCanvasFlashAS3.markerSetBoundCheckEnabled (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_METHOD → GUI.WGVehicleMarkersCanvasFlashAS3.markerSetCullPlanarEnabled (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_METHOD → GUI.WGVehicleMarkersCanvasFlashAS3.markerSetLocationOffset (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_METHOD → GUI.WGVehicleMarkersCanvasFlashAS3.markerSetMarkerObjectInFocus (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_METHOD → GUI.WGVehicleMarkersCanvasFlashAS3.markerSetMatrix (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_METHOD → GUI.WGVehicleMarkersCanvasFlashAS3.markerSetMinScale (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_METHOD → GUI.WGVehicleMarkersCanvasFlashAS3.markerSetRenderInfo (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_METHOD → GUI.WGVehicleMarkersCanvasFlashAS3.markerSetSticky (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_METHOD → GUI.WGVehicleMarkersCanvasFlashAS3.setIsPivotAtCamera (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_METHOD → GUI.WGVehicleMarkersCanvasFlashAS3.setMetersLocalization (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_METHOD → GUI.WGVehicleMarkersCanvasFlashAS3.updateCameraAimOffset (Runtime class dictionary)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_PROPERTY → GUI.WGVehicleMarkersCanvasFlashAS3.activeCameraAimOffset (Runtime property descriptor)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_PROPERTY → GUI.WGVehicleMarkersCanvasFlashAS3.scaleProperties (Runtime property descriptor)
- GUI.WGVehicleMarkersCanvasFlashAS3 — DECLARES_PROPERTY → GUI.WGVehicleMarkersCanvasFlashAS3.stickyMarkerRadiusScale (Runtime property descriptor)
- GUI.WGVehicleMarkersCanvasFlashAS3 — INHERITS → GUI.Flash (Runtime class __bases__)
- GUI.WGVehicleMarkersMatrixProvider — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- GUI.Window — DECLARES_PROPERTY → GUI.Window.maxScroll (Runtime property descriptor)
- GUI.Window — DECLARES_PROPERTY → GUI.Window.minScroll (Runtime property descriptor)
- GUI.Window — DECLARES_PROPERTY → GUI.Window.scroll (Runtime property descriptor)
- GUI.Window — INHERITS → GUI.Simple (Runtime class __bases__)
- GUI.WorldToClipMP — DECLARES_PROPERTY → GUI.WorldToClipMP.onlyFront (Runtime property descriptor)
- GUI.WorldToClipMP — DECLARES_PROPERTY → GUI.WorldToClipMP.target (Runtime property descriptor)
- GUI.WorldToClipMP — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- GUI.WulfFlashComponent — INHERITS → GUI.Flash (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:30Z | runtime_introspection | Read-only REPL inventory: 387 symbols and 354 relationships.
