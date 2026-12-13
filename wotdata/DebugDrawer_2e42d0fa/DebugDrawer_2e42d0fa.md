# DebugDrawer runtime API

- Module: DebugDrawer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:56Z
- Symbols: 239
- Resources: 0

## Runtime symbols

### DebugDrawer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "Axes", 
    "AxesBuilder", 
    "BM_ADDITIVE", 
    "BM_ADDITIVE_NO_SCALING", 
    "BM_OPAQUE", 
    "BM_STANDARD", 
    "BM_SUBTRACTIVE", 
    "BM_SUBTRACTIVE_REVERSED_NO_SCALING", 
    "BM_TRANSPARENT", 
    "BlendMode", 
    "Bullet", 
    "BulletBuilder", 
    "Cone", 
    "ConeBuilderBuilder", 
    "ConeTransformableBuilder", 
    "Cube", 
    "CubeBuilderBuilder", 
    "CubeTransformableBuilder", 
    "Cylinder", 
    "CylinderBuilderBuilder", 
    "CylinderTransformableBuilder", 
    "DebugDrawer", 
    "Frustum", 
    "FrustumBuilder", 
    "Label", 
    "LabelBuilder", 
    "Line", 
    "LineBuilder", 
    "RGBCube", 
    "RGBCubeBuilderBuilder", 
    "RGBCubeTransformableBuilder", 
    "Rect2D", 
    "Rect2DBuilder", 
    "Sector", 
    "SectorBuilder", 
    "Sphere", 
    "SphereBuilderBuilder", 
    "SphereTransformableBuilder", 
    "Star", 
    "StarBuilder", 
    "VisualBuilder", 
    "VisualBuilderBuilderBuilder", 
    "VisualBuilderTransformableBuilder", 
    "drawCube", 
    "drawCylinder", 
    "drawSphere"
  ]
}

### DebugDrawer.Axes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "centerColour", 
    "size", 
    "transform", 
    "xColour", 
    "xEndColour", 
    "xStartColour", 
    "yColour", 
    "yEndColour", 
    "yStartColour", 
    "zColour", 
    "zEndColour", 
    "zStartColour"
  ], 
  "bases": [
    "DebugDrawer.AxesBuilder"
  ]
}

### DebugDrawer.Axes.centerColour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

centerColour(self: DebugDrawer.Axes, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Axes"
}

### DebugDrawer.Axes.size

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

size(self: DebugDrawer.Axes, arg0: float) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Axes"
}

### DebugDrawer.Axes.transform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

transform(self: DebugDrawer.Axes, arg0: Matrix) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Axes"
}

### DebugDrawer.Axes.xColour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

xColour(self: DebugDrawer.Axes, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Axes"
}

### DebugDrawer.Axes.xEndColour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

xEndColour(self: DebugDrawer.Axes, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Axes"
}

### DebugDrawer.Axes.xStartColour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

xStartColour(self: DebugDrawer.Axes, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Axes"
}

### DebugDrawer.Axes.yColour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

yColour(self: DebugDrawer.Axes, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Axes"
}

### DebugDrawer.Axes.yEndColour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

yEndColour(self: DebugDrawer.Axes, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Axes"
}

### DebugDrawer.Axes.yStartColour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

yStartColour(self: DebugDrawer.Axes, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Axes"
}

### DebugDrawer.Axes.zColour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zColour(self: DebugDrawer.Axes, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Axes"
}

### DebugDrawer.Axes.zEndColour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zEndColour(self: DebugDrawer.Axes, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Axes"
}

### DebugDrawer.Axes.zStartColour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zStartColour(self: DebugDrawer.Axes, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Axes"
}

### DebugDrawer.AxesBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "blendMode", 
    "doubleSided", 
    "texture", 
    "wireframe", 
    "zTest", 
    "zWrite"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DebugDrawer.AxesBuilder.blendMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

blendMode(self: DebugDrawer.AxesBuilder, arg0: DebugDrawer.BlendMode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.AxesBuilder"
}

### DebugDrawer.AxesBuilder.doubleSided

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

doubleSided(self: DebugDrawer.AxesBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.AxesBuilder"
}

### DebugDrawer.AxesBuilder.texture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

texture(self: DebugDrawer.AxesBuilder, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.AxesBuilder"
}

### DebugDrawer.AxesBuilder.wireframe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

wireframe(self: DebugDrawer.AxesBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.AxesBuilder"
}

### DebugDrawer.AxesBuilder.zTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zTest(self: DebugDrawer.AxesBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.AxesBuilder"
}

### DebugDrawer.AxesBuilder.zWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zWrite(self: DebugDrawer.AxesBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.AxesBuilder"
}

### DebugDrawer.BlendMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  BM_SUBTRACTIVE

  BM_OPAQUE

  BM_ADDITIVE_NO_SCALING

  BM_TRANSPARENT

  BM_STANDARD

  BM_ADDITIVE

  BM_SUBTRACTIVE_REVERSED_NO_SCALING

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BM_ADDITIVE", 
    "BM_ADDITIVE_NO_SCALING", 
    "BM_OPAQUE", 
    "BM_STANDARD", 
    "BM_SUBTRACTIVE", 
    "BM_SUBTRACTIVE_REVERSED_NO_SCALING", 
    "BM_TRANSPARENT", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DebugDrawer.BlendMode.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawer.BlendMode"
}

### DebugDrawer.Bullet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "colour", 
    "point", 
    "pointColoured", 
    "width"
  ], 
  "bases": [
    "DebugDrawer.BulletBuilder"
  ]
}

### DebugDrawer.Bullet.colour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

colour(self: DebugDrawer.Bullet, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Bullet"
}

### DebugDrawer.Bullet.point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

point(self: DebugDrawer.Bullet, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Bullet"
}

### DebugDrawer.Bullet.pointColoured

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pointColoured(self: DebugDrawer.Bullet, arg0: Vector3, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Bullet"
}

### DebugDrawer.Bullet.width

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

width(self: DebugDrawer.Bullet, arg0: float) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Bullet"
}

### DebugDrawer.BulletBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "blendMode", 
    "doubleSided", 
    "texture", 
    "wireframe", 
    "zTest", 
    "zWrite"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DebugDrawer.BulletBuilder.blendMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

blendMode(self: DebugDrawer.BulletBuilder, arg0: DebugDrawer.BlendMode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.BulletBuilder"
}

### DebugDrawer.BulletBuilder.doubleSided

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

doubleSided(self: DebugDrawer.BulletBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.BulletBuilder"
}

### DebugDrawer.BulletBuilder.texture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

texture(self: DebugDrawer.BulletBuilder, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.BulletBuilder"
}

### DebugDrawer.BulletBuilder.wireframe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

wireframe(self: DebugDrawer.BulletBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.BulletBuilder"
}

### DebugDrawer.BulletBuilder.zTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zTest(self: DebugDrawer.BulletBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.BulletBuilder"
}

### DebugDrawer.BulletBuilder.zWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zWrite(self: DebugDrawer.BulletBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.BulletBuilder"
}

### DebugDrawer.Cone

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "height", 
    "radius"
  ], 
  "bases": [
    "DebugDrawer.ConeTransformableBuilder"
  ]
}

### DebugDrawer.Cone.height

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

height(self: DebugDrawer.Cone, arg0: float) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Cone"
}

### DebugDrawer.Cone.radius

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

radius(self: DebugDrawer.Cone, arg0: float) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Cone"
}

### DebugDrawer.ConeBuilderBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "blendMode", 
    "doubleSided", 
    "texture", 
    "wireframe", 
    "zTest", 
    "zWrite"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DebugDrawer.ConeBuilderBuilder.blendMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

blendMode(self: DebugDrawer.ConeBuilderBuilder, arg0: DebugDrawer.BlendMode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.ConeBuilderBuilder"
}

### DebugDrawer.ConeBuilderBuilder.doubleSided

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

doubleSided(self: DebugDrawer.ConeBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.ConeBuilderBuilder"
}

### DebugDrawer.ConeBuilderBuilder.texture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

texture(self: DebugDrawer.ConeBuilderBuilder, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.ConeBuilderBuilder"
}

### DebugDrawer.ConeBuilderBuilder.wireframe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

wireframe(self: DebugDrawer.ConeBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.ConeBuilderBuilder"
}

### DebugDrawer.ConeBuilderBuilder.zTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zTest(self: DebugDrawer.ConeBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.ConeBuilderBuilder"
}

### DebugDrawer.ConeBuilderBuilder.zWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zWrite(self: DebugDrawer.ConeBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.ConeBuilderBuilder"
}

### DebugDrawer.ConeTransformableBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "aabb", 
    "colour", 
    "obb", 
    "position", 
    "rotation", 
    "scale", 
    "transform"
  ], 
  "bases": [
    "DebugDrawer.ConeBuilderBuilder"
  ]
}

### DebugDrawer.ConeTransformableBuilder.aabb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

aabb(self: DebugDrawer.ConeTransformableBuilder, arg0: Vector3, arg1: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.ConeTransformableBuilder"
}

### DebugDrawer.ConeTransformableBuilder.colour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

colour(self: DebugDrawer.ConeTransformableBuilder, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.ConeTransformableBuilder"
}

### DebugDrawer.ConeTransformableBuilder.obb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

obb(self: DebugDrawer.ConeTransformableBuilder, arg0: Matrix) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.ConeTransformableBuilder"
}

### DebugDrawer.ConeTransformableBuilder.position

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

position(self: DebugDrawer.ConeTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.ConeTransformableBuilder"
}

### DebugDrawer.ConeTransformableBuilder.rotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rotation(self: DebugDrawer.ConeTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.ConeTransformableBuilder"
}

### DebugDrawer.ConeTransformableBuilder.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: DebugDrawer.ConeTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.ConeTransformableBuilder"
}

### DebugDrawer.ConeTransformableBuilder.transform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

transform(self: DebugDrawer.ConeTransformableBuilder, arg0: Matrix) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.ConeTransformableBuilder"
}

### DebugDrawer.Cube

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "DebugDrawer.CubeTransformableBuilder"
  ]
}

### DebugDrawer.CubeBuilderBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "blendMode", 
    "doubleSided", 
    "texture", 
    "wireframe", 
    "zTest", 
    "zWrite"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DebugDrawer.CubeBuilderBuilder.blendMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

blendMode(self: DebugDrawer.CubeBuilderBuilder, arg0: DebugDrawer.BlendMode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CubeBuilderBuilder"
}

### DebugDrawer.CubeBuilderBuilder.doubleSided

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

doubleSided(self: DebugDrawer.CubeBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CubeBuilderBuilder"
}

### DebugDrawer.CubeBuilderBuilder.texture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

texture(self: DebugDrawer.CubeBuilderBuilder, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CubeBuilderBuilder"
}

### DebugDrawer.CubeBuilderBuilder.wireframe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

wireframe(self: DebugDrawer.CubeBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CubeBuilderBuilder"
}

### DebugDrawer.CubeBuilderBuilder.zTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zTest(self: DebugDrawer.CubeBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CubeBuilderBuilder"
}

### DebugDrawer.CubeBuilderBuilder.zWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zWrite(self: DebugDrawer.CubeBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CubeBuilderBuilder"
}

### DebugDrawer.CubeTransformableBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "aabb", 
    "colour", 
    "obb", 
    "position", 
    "rotation", 
    "scale", 
    "transform"
  ], 
  "bases": [
    "DebugDrawer.CubeBuilderBuilder"
  ]
}

### DebugDrawer.CubeTransformableBuilder.aabb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

aabb(self: DebugDrawer.CubeTransformableBuilder, arg0: Vector3, arg1: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CubeTransformableBuilder"
}

### DebugDrawer.CubeTransformableBuilder.colour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

colour(self: DebugDrawer.CubeTransformableBuilder, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CubeTransformableBuilder"
}

### DebugDrawer.CubeTransformableBuilder.obb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

obb(self: DebugDrawer.CubeTransformableBuilder, arg0: Matrix) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CubeTransformableBuilder"
}

### DebugDrawer.CubeTransformableBuilder.position

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

position(self: DebugDrawer.CubeTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CubeTransformableBuilder"
}

### DebugDrawer.CubeTransformableBuilder.rotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rotation(self: DebugDrawer.CubeTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CubeTransformableBuilder"
}

### DebugDrawer.CubeTransformableBuilder.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: DebugDrawer.CubeTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CubeTransformableBuilder"
}

### DebugDrawer.CubeTransformableBuilder.transform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

transform(self: DebugDrawer.CubeTransformableBuilder, arg0: Matrix) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CubeTransformableBuilder"
}

### DebugDrawer.Cylinder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "endPoints", 
    "height", 
    "radius"
  ], 
  "bases": [
    "DebugDrawer.CylinderTransformableBuilder"
  ]
}

### DebugDrawer.Cylinder.endPoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

endPoints(self: DebugDrawer.Cylinder, arg0: Vector3, arg1: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Cylinder"
}

### DebugDrawer.Cylinder.height

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

height(self: DebugDrawer.Cylinder, arg0: float) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Cylinder"
}

### DebugDrawer.Cylinder.radius

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

radius(self: DebugDrawer.Cylinder, arg0: float) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Cylinder"
}

### DebugDrawer.CylinderBuilderBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "blendMode", 
    "doubleSided", 
    "texture", 
    "wireframe", 
    "zTest", 
    "zWrite"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DebugDrawer.CylinderBuilderBuilder.blendMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

blendMode(self: DebugDrawer.CylinderBuilderBuilder, arg0: DebugDrawer.BlendMode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CylinderBuilderBuilder"
}

### DebugDrawer.CylinderBuilderBuilder.doubleSided

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

doubleSided(self: DebugDrawer.CylinderBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CylinderBuilderBuilder"
}

### DebugDrawer.CylinderBuilderBuilder.texture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

texture(self: DebugDrawer.CylinderBuilderBuilder, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CylinderBuilderBuilder"
}

### DebugDrawer.CylinderBuilderBuilder.wireframe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

wireframe(self: DebugDrawer.CylinderBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CylinderBuilderBuilder"
}

### DebugDrawer.CylinderBuilderBuilder.zTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zTest(self: DebugDrawer.CylinderBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CylinderBuilderBuilder"
}

### DebugDrawer.CylinderBuilderBuilder.zWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zWrite(self: DebugDrawer.CylinderBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CylinderBuilderBuilder"
}

### DebugDrawer.CylinderTransformableBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "aabb", 
    "colour", 
    "obb", 
    "position", 
    "rotation", 
    "scale", 
    "transform"
  ], 
  "bases": [
    "DebugDrawer.CylinderBuilderBuilder"
  ]
}

### DebugDrawer.CylinderTransformableBuilder.aabb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

aabb(self: DebugDrawer.CylinderTransformableBuilder, arg0: Vector3, arg1: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CylinderTransformableBuilder"
}

### DebugDrawer.CylinderTransformableBuilder.colour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

colour(self: DebugDrawer.CylinderTransformableBuilder, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CylinderTransformableBuilder"
}

### DebugDrawer.CylinderTransformableBuilder.obb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

obb(self: DebugDrawer.CylinderTransformableBuilder, arg0: Matrix) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CylinderTransformableBuilder"
}

### DebugDrawer.CylinderTransformableBuilder.position

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

position(self: DebugDrawer.CylinderTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CylinderTransformableBuilder"
}

### DebugDrawer.CylinderTransformableBuilder.rotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rotation(self: DebugDrawer.CylinderTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CylinderTransformableBuilder"
}

### DebugDrawer.CylinderTransformableBuilder.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: DebugDrawer.CylinderTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CylinderTransformableBuilder"
}

### DebugDrawer.CylinderTransformableBuilder.transform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

transform(self: DebugDrawer.CylinderTransformableBuilder, arg0: Matrix) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.CylinderTransformableBuilder"
}

### DebugDrawer.DebugDrawer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "axes", 
    "bullet", 
    "cone", 
    "cube", 
    "cylinder", 
    "frustum", 
    "label", 
    "line", 
    "rect2D", 
    "rgbCube", 
    "sector", 
    "sphere", 
    "star", 
    "visual"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DebugDrawer.DebugDrawer.axes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

axes(self: DebugDrawer.DebugDrawer) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.DebugDrawer"
}

### DebugDrawer.DebugDrawer.bullet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

bullet(self: DebugDrawer.DebugDrawer) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.DebugDrawer"
}

### DebugDrawer.DebugDrawer.cone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cone(self: DebugDrawer.DebugDrawer) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.DebugDrawer"
}

### DebugDrawer.DebugDrawer.cube

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cube(self: DebugDrawer.DebugDrawer) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.DebugDrawer"
}

### DebugDrawer.DebugDrawer.cylinder

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cylinder(self: DebugDrawer.DebugDrawer) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.DebugDrawer"
}

### DebugDrawer.DebugDrawer.frustum

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

frustum(self: DebugDrawer.DebugDrawer) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.DebugDrawer"
}

### DebugDrawer.DebugDrawer.label

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

label(self: DebugDrawer.DebugDrawer) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.DebugDrawer"
}

### DebugDrawer.DebugDrawer.line

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

line(self: DebugDrawer.DebugDrawer) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.DebugDrawer"
}

### DebugDrawer.DebugDrawer.rect2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rect2D(self: DebugDrawer.DebugDrawer) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.DebugDrawer"
}

### DebugDrawer.DebugDrawer.rgbCube

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rgbCube(self: DebugDrawer.DebugDrawer) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.DebugDrawer"
}

### DebugDrawer.DebugDrawer.sector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

sector(self: DebugDrawer.DebugDrawer) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.DebugDrawer"
}

### DebugDrawer.DebugDrawer.sphere

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

sphere(self: DebugDrawer.DebugDrawer) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.DebugDrawer"
}

### DebugDrawer.DebugDrawer.star

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

star(self: DebugDrawer.DebugDrawer) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.DebugDrawer"
}

### DebugDrawer.DebugDrawer.visual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

visual(self: DebugDrawer.DebugDrawer) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.DebugDrawer"
}

### DebugDrawer.Frustum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "colour", 
    "frustum", 
    "width"
  ], 
  "bases": [
    "DebugDrawer.FrustumBuilder"
  ]
}

### DebugDrawer.Frustum.colour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

colour(self: DebugDrawer.Frustum, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Frustum"
}

### DebugDrawer.Frustum.frustum

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

frustum(self: DebugDrawer.Frustum, arg0: Matrix) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Frustum"
}

### DebugDrawer.Frustum.width

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

width(self: DebugDrawer.Frustum, arg0: float) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Frustum"
}

### DebugDrawer.FrustumBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "blendMode", 
    "doubleSided", 
    "texture", 
    "wireframe", 
    "zTest", 
    "zWrite"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DebugDrawer.FrustumBuilder.blendMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

blendMode(self: DebugDrawer.FrustumBuilder, arg0: DebugDrawer.BlendMode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.FrustumBuilder"
}

### DebugDrawer.FrustumBuilder.doubleSided

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

doubleSided(self: DebugDrawer.FrustumBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.FrustumBuilder"
}

### DebugDrawer.FrustumBuilder.texture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

texture(self: DebugDrawer.FrustumBuilder, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.FrustumBuilder"
}

### DebugDrawer.FrustumBuilder.wireframe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

wireframe(self: DebugDrawer.FrustumBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.FrustumBuilder"
}

### DebugDrawer.FrustumBuilder.zTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zTest(self: DebugDrawer.FrustumBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.FrustumBuilder"
}

### DebugDrawer.FrustumBuilder.zWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zWrite(self: DebugDrawer.FrustumBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.FrustumBuilder"
}

### DebugDrawer.Label

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "colour", 
    "font", 
    "position", 
    "text"
  ], 
  "bases": [
    "DebugDrawer.LabelBuilder"
  ]
}

### DebugDrawer.Label.colour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

colour(self: DebugDrawer.Label, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Label"
}

### DebugDrawer.Label.font

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

font(self: DebugDrawer.Label, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Label"
}

### DebugDrawer.Label.position

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

position(self: DebugDrawer.Label, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Label"
}

### DebugDrawer.Label.text

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

text(self: DebugDrawer.Label, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Label"
}

### DebugDrawer.LabelBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "blendMode", 
    "doubleSided", 
    "texture", 
    "wireframe", 
    "zTest", 
    "zWrite"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DebugDrawer.LabelBuilder.blendMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

blendMode(self: DebugDrawer.LabelBuilder, arg0: DebugDrawer.BlendMode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.LabelBuilder"
}

### DebugDrawer.LabelBuilder.doubleSided

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

doubleSided(self: DebugDrawer.LabelBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.LabelBuilder"
}

### DebugDrawer.LabelBuilder.texture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

texture(self: DebugDrawer.LabelBuilder, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.LabelBuilder"
}

### DebugDrawer.LabelBuilder.wireframe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

wireframe(self: DebugDrawer.LabelBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.LabelBuilder"
}

### DebugDrawer.LabelBuilder.zTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zTest(self: DebugDrawer.LabelBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.LabelBuilder"
}

### DebugDrawer.LabelBuilder.zWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zWrite(self: DebugDrawer.LabelBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.LabelBuilder"
}

### DebugDrawer.Line

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "animationSpeed", 
    "colour", 
    "dashDistance", 
    "dotDistance", 
    "lineStripTopology", 
    "point", 
    "point2D", 
    "point2DColoured", 
    "pointColoured", 
    "points", 
    "points2D", 
    "points2DColoured", 
    "pointsColoured", 
    "width"
  ], 
  "bases": [
    "DebugDrawer.LineBuilder"
  ]
}

### DebugDrawer.Line.animationSpeed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

animationSpeed(self: DebugDrawer.Line, arg0: float) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Line"
}

### DebugDrawer.Line.colour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

colour(self: DebugDrawer.Line, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Line"
}

### DebugDrawer.Line.dashDistance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dashDistance(self: DebugDrawer.Line, arg0: float) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Line"
}

### DebugDrawer.Line.dotDistance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dotDistance(self: DebugDrawer.Line, arg0: float) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Line"
}

### DebugDrawer.Line.lineStripTopology

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lineStripTopology(self: DebugDrawer.Line, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Line"
}

### DebugDrawer.Line.point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

point(self: DebugDrawer.Line, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Line"
}

### DebugDrawer.Line.point2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

point2D(self: DebugDrawer.Line, arg0: Vector2) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Line"
}

### DebugDrawer.Line.point2DColoured

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

point2DColoured(self: DebugDrawer.Line, arg0: Vector2, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Line"
}

### DebugDrawer.Line.pointColoured

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pointColoured(self: DebugDrawer.Line, arg0: Vector3, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Line"
}

### DebugDrawer.Line.points

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

points(self: DebugDrawer.Line, arg0: List[Vector3]) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Line"
}

### DebugDrawer.Line.points2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

points2D(self: DebugDrawer.Line, arg0: List[Vector2]) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Line"
}

### DebugDrawer.Line.points2DColoured

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

points2DColoured(self: DebugDrawer.Line, arg0: List[Vector2], arg1: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Line"
}

### DebugDrawer.Line.pointsColoured

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pointsColoured(self: DebugDrawer.Line, arg0: List[Vector3], arg1: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Line"
}

### DebugDrawer.Line.width

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

width(self: DebugDrawer.Line, arg0: float) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Line"
}

### DebugDrawer.LineBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "blendMode", 
    "doubleSided", 
    "texture", 
    "wireframe", 
    "zTest", 
    "zWrite"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DebugDrawer.LineBuilder.blendMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

blendMode(self: DebugDrawer.LineBuilder, arg0: DebugDrawer.BlendMode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.LineBuilder"
}

### DebugDrawer.LineBuilder.doubleSided

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

doubleSided(self: DebugDrawer.LineBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.LineBuilder"
}

### DebugDrawer.LineBuilder.texture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

texture(self: DebugDrawer.LineBuilder, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.LineBuilder"
}

### DebugDrawer.LineBuilder.wireframe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

wireframe(self: DebugDrawer.LineBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.LineBuilder"
}

### DebugDrawer.LineBuilder.zTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zTest(self: DebugDrawer.LineBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.LineBuilder"
}

### DebugDrawer.LineBuilder.zWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zWrite(self: DebugDrawer.LineBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.LineBuilder"
}

### DebugDrawer.RGBCube

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "DebugDrawer.RGBCubeTransformableBuilder"
  ]
}

### DebugDrawer.RGBCubeBuilderBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "blendMode", 
    "doubleSided", 
    "texture", 
    "wireframe", 
    "zTest", 
    "zWrite"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DebugDrawer.RGBCubeBuilderBuilder.blendMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

blendMode(self: DebugDrawer.RGBCubeBuilderBuilder, arg0: DebugDrawer.BlendMode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.RGBCubeBuilderBuilder"
}

### DebugDrawer.RGBCubeBuilderBuilder.doubleSided

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

doubleSided(self: DebugDrawer.RGBCubeBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.RGBCubeBuilderBuilder"
}

### DebugDrawer.RGBCubeBuilderBuilder.texture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

texture(self: DebugDrawer.RGBCubeBuilderBuilder, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.RGBCubeBuilderBuilder"
}

### DebugDrawer.RGBCubeBuilderBuilder.wireframe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

wireframe(self: DebugDrawer.RGBCubeBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.RGBCubeBuilderBuilder"
}

### DebugDrawer.RGBCubeBuilderBuilder.zTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zTest(self: DebugDrawer.RGBCubeBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.RGBCubeBuilderBuilder"
}

### DebugDrawer.RGBCubeBuilderBuilder.zWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zWrite(self: DebugDrawer.RGBCubeBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.RGBCubeBuilderBuilder"
}

### DebugDrawer.RGBCubeTransformableBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "aabb", 
    "colour", 
    "obb", 
    "position", 
    "rotation", 
    "scale", 
    "transform"
  ], 
  "bases": [
    "DebugDrawer.RGBCubeBuilderBuilder"
  ]
}

### DebugDrawer.RGBCubeTransformableBuilder.aabb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

aabb(self: DebugDrawer.RGBCubeTransformableBuilder, arg0: Vector3, arg1: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.RGBCubeTransformableBuilder"
}

### DebugDrawer.RGBCubeTransformableBuilder.colour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

colour(self: DebugDrawer.RGBCubeTransformableBuilder, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.RGBCubeTransformableBuilder"
}

### DebugDrawer.RGBCubeTransformableBuilder.obb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

obb(self: DebugDrawer.RGBCubeTransformableBuilder, arg0: Matrix) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.RGBCubeTransformableBuilder"
}

### DebugDrawer.RGBCubeTransformableBuilder.position

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

position(self: DebugDrawer.RGBCubeTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.RGBCubeTransformableBuilder"
}

### DebugDrawer.RGBCubeTransformableBuilder.rotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rotation(self: DebugDrawer.RGBCubeTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.RGBCubeTransformableBuilder"
}

### DebugDrawer.RGBCubeTransformableBuilder.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: DebugDrawer.RGBCubeTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.RGBCubeTransformableBuilder"
}

### DebugDrawer.RGBCubeTransformableBuilder.transform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

transform(self: DebugDrawer.RGBCubeTransformableBuilder, arg0: Matrix) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.RGBCubeTransformableBuilder"
}

### DebugDrawer.Rect2D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "depth", 
    "p1", 
    "p2", 
    "solidColour", 
    "strokeColour", 
    "strokeWidth"
  ], 
  "bases": [
    "DebugDrawer.Rect2DBuilder"
  ]
}

### DebugDrawer.Rect2D.depth

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

depth(self: DebugDrawer.Rect2D, arg0: float) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Rect2D"
}

### DebugDrawer.Rect2D.p1

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

p1(self: DebugDrawer.Rect2D, arg0: Vector2) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Rect2D"
}

### DebugDrawer.Rect2D.p2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

p2(self: DebugDrawer.Rect2D, arg0: Vector2) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Rect2D"
}

### DebugDrawer.Rect2D.solidColour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

solidColour(self: DebugDrawer.Rect2D, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Rect2D"
}

### DebugDrawer.Rect2D.strokeColour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

strokeColour(self: DebugDrawer.Rect2D, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Rect2D"
}

### DebugDrawer.Rect2D.strokeWidth

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

strokeWidth(self: DebugDrawer.Rect2D, arg0: float) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Rect2D"
}

### DebugDrawer.Rect2DBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "blendMode", 
    "doubleSided", 
    "texture", 
    "wireframe", 
    "zTest", 
    "zWrite"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DebugDrawer.Rect2DBuilder.blendMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

blendMode(self: DebugDrawer.Rect2DBuilder, arg0: DebugDrawer.BlendMode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Rect2DBuilder"
}

### DebugDrawer.Rect2DBuilder.doubleSided

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

doubleSided(self: DebugDrawer.Rect2DBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Rect2DBuilder"
}

### DebugDrawer.Rect2DBuilder.texture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

texture(self: DebugDrawer.Rect2DBuilder, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Rect2DBuilder"
}

### DebugDrawer.Rect2DBuilder.wireframe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

wireframe(self: DebugDrawer.Rect2DBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Rect2DBuilder"
}

### DebugDrawer.Rect2DBuilder.zTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zTest(self: DebugDrawer.Rect2DBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Rect2DBuilder"
}

### DebugDrawer.Rect2DBuilder.zWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zWrite(self: DebugDrawer.Rect2DBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Rect2DBuilder"
}

### DebugDrawer.Sector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "angles", 
    "colour", 
    "position", 
    "radius"
  ], 
  "bases": [
    "DebugDrawer.SectorBuilder"
  ]
}

### DebugDrawer.Sector.angles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angles(self: DebugDrawer.Sector, arg0: float, arg1: float) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Sector"
}

### DebugDrawer.Sector.colour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

colour(self: DebugDrawer.Sector, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Sector"
}

### DebugDrawer.Sector.position

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

position(self: DebugDrawer.Sector, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Sector"
}

### DebugDrawer.Sector.radius

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

radius(self: DebugDrawer.Sector, arg0: float) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Sector"
}

### DebugDrawer.SectorBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "blendMode", 
    "doubleSided", 
    "texture", 
    "wireframe", 
    "zTest", 
    "zWrite"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DebugDrawer.SectorBuilder.blendMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

blendMode(self: DebugDrawer.SectorBuilder, arg0: DebugDrawer.BlendMode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SectorBuilder"
}

### DebugDrawer.SectorBuilder.doubleSided

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

doubleSided(self: DebugDrawer.SectorBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SectorBuilder"
}

### DebugDrawer.SectorBuilder.texture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

texture(self: DebugDrawer.SectorBuilder, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SectorBuilder"
}

### DebugDrawer.SectorBuilder.wireframe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

wireframe(self: DebugDrawer.SectorBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SectorBuilder"
}

### DebugDrawer.SectorBuilder.zTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zTest(self: DebugDrawer.SectorBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SectorBuilder"
}

### DebugDrawer.SectorBuilder.zWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zWrite(self: DebugDrawer.SectorBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SectorBuilder"
}

### DebugDrawer.Sphere

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "radius"
  ], 
  "bases": [
    "DebugDrawer.SphereTransformableBuilder"
  ]
}

### DebugDrawer.Sphere.radius

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

radius(self: DebugDrawer.Sphere, arg0: float) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Sphere"
}

### DebugDrawer.SphereBuilderBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "blendMode", 
    "doubleSided", 
    "texture", 
    "wireframe", 
    "zTest", 
    "zWrite"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DebugDrawer.SphereBuilderBuilder.blendMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

blendMode(self: DebugDrawer.SphereBuilderBuilder, arg0: DebugDrawer.BlendMode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SphereBuilderBuilder"
}

### DebugDrawer.SphereBuilderBuilder.doubleSided

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

doubleSided(self: DebugDrawer.SphereBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SphereBuilderBuilder"
}

### DebugDrawer.SphereBuilderBuilder.texture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

texture(self: DebugDrawer.SphereBuilderBuilder, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SphereBuilderBuilder"
}

### DebugDrawer.SphereBuilderBuilder.wireframe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

wireframe(self: DebugDrawer.SphereBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SphereBuilderBuilder"
}

### DebugDrawer.SphereBuilderBuilder.zTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zTest(self: DebugDrawer.SphereBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SphereBuilderBuilder"
}

### DebugDrawer.SphereBuilderBuilder.zWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zWrite(self: DebugDrawer.SphereBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SphereBuilderBuilder"
}

### DebugDrawer.SphereTransformableBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "aabb", 
    "colour", 
    "obb", 
    "position", 
    "rotation", 
    "scale", 
    "transform"
  ], 
  "bases": [
    "DebugDrawer.SphereBuilderBuilder"
  ]
}

### DebugDrawer.SphereTransformableBuilder.aabb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

aabb(self: DebugDrawer.SphereTransformableBuilder, arg0: Vector3, arg1: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SphereTransformableBuilder"
}

### DebugDrawer.SphereTransformableBuilder.colour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

colour(self: DebugDrawer.SphereTransformableBuilder, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SphereTransformableBuilder"
}

### DebugDrawer.SphereTransformableBuilder.obb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

obb(self: DebugDrawer.SphereTransformableBuilder, arg0: Matrix) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SphereTransformableBuilder"
}

### DebugDrawer.SphereTransformableBuilder.position

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

position(self: DebugDrawer.SphereTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SphereTransformableBuilder"
}

### DebugDrawer.SphereTransformableBuilder.rotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rotation(self: DebugDrawer.SphereTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SphereTransformableBuilder"
}

### DebugDrawer.SphereTransformableBuilder.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: DebugDrawer.SphereTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SphereTransformableBuilder"
}

### DebugDrawer.SphereTransformableBuilder.transform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

transform(self: DebugDrawer.SphereTransformableBuilder, arg0: Matrix) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.SphereTransformableBuilder"
}

### DebugDrawer.Star

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "centerColour", 
    "edgeColour", 
    "position", 
    "radius"
  ], 
  "bases": [
    "DebugDrawer.StarBuilder"
  ]
}

### DebugDrawer.Star.centerColour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

centerColour(self: DebugDrawer.Star, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Star"
}

### DebugDrawer.Star.edgeColour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

edgeColour(self: DebugDrawer.Star, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Star"
}

### DebugDrawer.Star.position

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

position(self: DebugDrawer.Star, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Star"
}

### DebugDrawer.Star.radius

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

radius(self: DebugDrawer.Star, arg0: float) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.Star"
}

### DebugDrawer.StarBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "blendMode", 
    "doubleSided", 
    "texture", 
    "wireframe", 
    "zTest", 
    "zWrite"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DebugDrawer.StarBuilder.blendMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

blendMode(self: DebugDrawer.StarBuilder, arg0: DebugDrawer.BlendMode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.StarBuilder"
}

### DebugDrawer.StarBuilder.doubleSided

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

doubleSided(self: DebugDrawer.StarBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.StarBuilder"
}

### DebugDrawer.StarBuilder.texture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

texture(self: DebugDrawer.StarBuilder, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.StarBuilder"
}

### DebugDrawer.StarBuilder.wireframe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

wireframe(self: DebugDrawer.StarBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.StarBuilder"
}

### DebugDrawer.StarBuilder.zTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zTest(self: DebugDrawer.StarBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.StarBuilder"
}

### DebugDrawer.StarBuilder.zWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zWrite(self: DebugDrawer.StarBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.StarBuilder"
}

### DebugDrawer.VisualBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "visual"
  ], 
  "bases": [
    "DebugDrawer.VisualBuilderTransformableBuilder"
  ]
}

### DebugDrawer.VisualBuilder.visual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

visual(self: DebugDrawer.VisualBuilder, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.VisualBuilder"
}

### DebugDrawer.VisualBuilderBuilderBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "blendMode", 
    "doubleSided", 
    "texture", 
    "wireframe", 
    "zTest", 
    "zWrite"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DebugDrawer.VisualBuilderBuilderBuilder.blendMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

blendMode(self: DebugDrawer.VisualBuilderBuilderBuilder, arg0: DebugDrawer.BlendMode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.VisualBuilderBuilderBuilder"
}

### DebugDrawer.VisualBuilderBuilderBuilder.doubleSided

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

doubleSided(self: DebugDrawer.VisualBuilderBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.VisualBuilderBuilderBuilder"
}

### DebugDrawer.VisualBuilderBuilderBuilder.texture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

texture(self: DebugDrawer.VisualBuilderBuilderBuilder, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.VisualBuilderBuilderBuilder"
}

### DebugDrawer.VisualBuilderBuilderBuilder.wireframe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

wireframe(self: DebugDrawer.VisualBuilderBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.VisualBuilderBuilderBuilder"
}

### DebugDrawer.VisualBuilderBuilderBuilder.zTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zTest(self: DebugDrawer.VisualBuilderBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.VisualBuilderBuilderBuilder"
}

### DebugDrawer.VisualBuilderBuilderBuilder.zWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

zWrite(self: DebugDrawer.VisualBuilderBuilderBuilder, arg0: bool) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.VisualBuilderBuilderBuilder"
}

### DebugDrawer.VisualBuilderTransformableBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "aabb", 
    "colour", 
    "obb", 
    "position", 
    "rotation", 
    "scale", 
    "transform"
  ], 
  "bases": [
    "DebugDrawer.VisualBuilderBuilderBuilder"
  ]
}

### DebugDrawer.VisualBuilderTransformableBuilder.aabb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

aabb(self: DebugDrawer.VisualBuilderTransformableBuilder, arg0: Vector3, arg1: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.VisualBuilderTransformableBuilder"
}

### DebugDrawer.VisualBuilderTransformableBuilder.colour

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

colour(self: DebugDrawer.VisualBuilderTransformableBuilder, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.VisualBuilderTransformableBuilder"
}

### DebugDrawer.VisualBuilderTransformableBuilder.obb

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

obb(self: DebugDrawer.VisualBuilderTransformableBuilder, arg0: Matrix) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.VisualBuilderTransformableBuilder"
}

### DebugDrawer.VisualBuilderTransformableBuilder.position

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

position(self: DebugDrawer.VisualBuilderTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.VisualBuilderTransformableBuilder"
}

### DebugDrawer.VisualBuilderTransformableBuilder.rotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rotation(self: DebugDrawer.VisualBuilderTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.VisualBuilderTransformableBuilder"
}

### DebugDrawer.VisualBuilderTransformableBuilder.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: DebugDrawer.VisualBuilderTransformableBuilder, arg0: Vector3) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.VisualBuilderTransformableBuilder"
}

### DebugDrawer.VisualBuilderTransformableBuilder.transform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

transform(self: DebugDrawer.VisualBuilderTransformableBuilder, arg0: Matrix) -> object


Attributes JSON:
{
  "owner_class": "DebugDrawer.VisualBuilderTransformableBuilder"
}

### DebugDrawer.drawCube

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

drawCube(arg0: bool, arg1: int, arg2: Vector3, arg3: Vector3) -> None


Attributes JSON:
{
  "callable": true
}

### DebugDrawer.drawCylinder

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

drawCylinder(arg0: bool, arg1: int, arg2: Matrix, arg3: float, arg4: float) -> None


Attributes JSON:
{
  "callable": true
}

### DebugDrawer.drawSphere

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

drawSphere(arg0: bool, arg1: bool, arg2: int, arg3: Vector3, arg4: Vector3) -> None


Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- DebugDrawer.AxesBuilder — DECLARES_METHOD → DebugDrawer.AxesBuilder.blendMode (Runtime class dictionary)
- DebugDrawer.AxesBuilder — DECLARES_METHOD → DebugDrawer.AxesBuilder.doubleSided (Runtime class dictionary)
- DebugDrawer.AxesBuilder — DECLARES_METHOD → DebugDrawer.AxesBuilder.texture (Runtime class dictionary)
- DebugDrawer.AxesBuilder — DECLARES_METHOD → DebugDrawer.AxesBuilder.wireframe (Runtime class dictionary)
- DebugDrawer.AxesBuilder — DECLARES_METHOD → DebugDrawer.AxesBuilder.zTest (Runtime class dictionary)
- DebugDrawer.AxesBuilder — DECLARES_METHOD → DebugDrawer.AxesBuilder.zWrite (Runtime class dictionary)
- DebugDrawer.AxesBuilder — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawer.Axes — DECLARES_METHOD → DebugDrawer.Axes.centerColour (Runtime class dictionary)
- DebugDrawer.Axes — DECLARES_METHOD → DebugDrawer.Axes.size (Runtime class dictionary)
- DebugDrawer.Axes — DECLARES_METHOD → DebugDrawer.Axes.transform (Runtime class dictionary)
- DebugDrawer.Axes — DECLARES_METHOD → DebugDrawer.Axes.xColour (Runtime class dictionary)
- DebugDrawer.Axes — DECLARES_METHOD → DebugDrawer.Axes.xEndColour (Runtime class dictionary)
- DebugDrawer.Axes — DECLARES_METHOD → DebugDrawer.Axes.xStartColour (Runtime class dictionary)
- DebugDrawer.Axes — DECLARES_METHOD → DebugDrawer.Axes.yColour (Runtime class dictionary)
- DebugDrawer.Axes — DECLARES_METHOD → DebugDrawer.Axes.yEndColour (Runtime class dictionary)
- DebugDrawer.Axes — DECLARES_METHOD → DebugDrawer.Axes.yStartColour (Runtime class dictionary)
- DebugDrawer.Axes — DECLARES_METHOD → DebugDrawer.Axes.zColour (Runtime class dictionary)
- DebugDrawer.Axes — DECLARES_METHOD → DebugDrawer.Axes.zEndColour (Runtime class dictionary)
- DebugDrawer.Axes — DECLARES_METHOD → DebugDrawer.Axes.zStartColour (Runtime class dictionary)
- DebugDrawer.Axes — INHERITS → DebugDrawer.AxesBuilder (Runtime class __bases__)
- DebugDrawer.BlendMode — DECLARES_PROPERTY → DebugDrawer.BlendMode.name (Runtime property descriptor)
- DebugDrawer.BlendMode — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawer.BulletBuilder — DECLARES_METHOD → DebugDrawer.BulletBuilder.blendMode (Runtime class dictionary)
- DebugDrawer.BulletBuilder — DECLARES_METHOD → DebugDrawer.BulletBuilder.doubleSided (Runtime class dictionary)
- DebugDrawer.BulletBuilder — DECLARES_METHOD → DebugDrawer.BulletBuilder.texture (Runtime class dictionary)
- DebugDrawer.BulletBuilder — DECLARES_METHOD → DebugDrawer.BulletBuilder.wireframe (Runtime class dictionary)
- DebugDrawer.BulletBuilder — DECLARES_METHOD → DebugDrawer.BulletBuilder.zTest (Runtime class dictionary)
- DebugDrawer.BulletBuilder — DECLARES_METHOD → DebugDrawer.BulletBuilder.zWrite (Runtime class dictionary)
- DebugDrawer.BulletBuilder — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawer.Bullet — DECLARES_METHOD → DebugDrawer.Bullet.colour (Runtime class dictionary)
- DebugDrawer.Bullet — DECLARES_METHOD → DebugDrawer.Bullet.point (Runtime class dictionary)
- DebugDrawer.Bullet — DECLARES_METHOD → DebugDrawer.Bullet.pointColoured (Runtime class dictionary)
- DebugDrawer.Bullet — DECLARES_METHOD → DebugDrawer.Bullet.width (Runtime class dictionary)
- DebugDrawer.Bullet — INHERITS → DebugDrawer.BulletBuilder (Runtime class __bases__)
- DebugDrawer.ConeBuilderBuilder — DECLARES_METHOD → DebugDrawer.ConeBuilderBuilder.blendMode (Runtime class dictionary)
- DebugDrawer.ConeBuilderBuilder — DECLARES_METHOD → DebugDrawer.ConeBuilderBuilder.doubleSided (Runtime class dictionary)
- DebugDrawer.ConeBuilderBuilder — DECLARES_METHOD → DebugDrawer.ConeBuilderBuilder.texture (Runtime class dictionary)
- DebugDrawer.ConeBuilderBuilder — DECLARES_METHOD → DebugDrawer.ConeBuilderBuilder.wireframe (Runtime class dictionary)
- DebugDrawer.ConeBuilderBuilder — DECLARES_METHOD → DebugDrawer.ConeBuilderBuilder.zTest (Runtime class dictionary)
- DebugDrawer.ConeBuilderBuilder — DECLARES_METHOD → DebugDrawer.ConeBuilderBuilder.zWrite (Runtime class dictionary)
- DebugDrawer.ConeBuilderBuilder — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawer.ConeTransformableBuilder — DECLARES_METHOD → DebugDrawer.ConeTransformableBuilder.aabb (Runtime class dictionary)
- DebugDrawer.ConeTransformableBuilder — DECLARES_METHOD → DebugDrawer.ConeTransformableBuilder.colour (Runtime class dictionary)
- DebugDrawer.ConeTransformableBuilder — DECLARES_METHOD → DebugDrawer.ConeTransformableBuilder.obb (Runtime class dictionary)
- DebugDrawer.ConeTransformableBuilder — DECLARES_METHOD → DebugDrawer.ConeTransformableBuilder.position (Runtime class dictionary)
- DebugDrawer.ConeTransformableBuilder — DECLARES_METHOD → DebugDrawer.ConeTransformableBuilder.rotation (Runtime class dictionary)
- DebugDrawer.ConeTransformableBuilder — DECLARES_METHOD → DebugDrawer.ConeTransformableBuilder.scale (Runtime class dictionary)
- DebugDrawer.ConeTransformableBuilder — DECLARES_METHOD → DebugDrawer.ConeTransformableBuilder.transform (Runtime class dictionary)
- DebugDrawer.ConeTransformableBuilder — INHERITS → DebugDrawer.ConeBuilderBuilder (Runtime class __bases__)
- DebugDrawer.Cone — DECLARES_METHOD → DebugDrawer.Cone.height (Runtime class dictionary)
- DebugDrawer.Cone — DECLARES_METHOD → DebugDrawer.Cone.radius (Runtime class dictionary)
- DebugDrawer.Cone — INHERITS → DebugDrawer.ConeTransformableBuilder (Runtime class __bases__)
- DebugDrawer.CubeBuilderBuilder — DECLARES_METHOD → DebugDrawer.CubeBuilderBuilder.blendMode (Runtime class dictionary)
- DebugDrawer.CubeBuilderBuilder — DECLARES_METHOD → DebugDrawer.CubeBuilderBuilder.doubleSided (Runtime class dictionary)
- DebugDrawer.CubeBuilderBuilder — DECLARES_METHOD → DebugDrawer.CubeBuilderBuilder.texture (Runtime class dictionary)
- DebugDrawer.CubeBuilderBuilder — DECLARES_METHOD → DebugDrawer.CubeBuilderBuilder.wireframe (Runtime class dictionary)
- DebugDrawer.CubeBuilderBuilder — DECLARES_METHOD → DebugDrawer.CubeBuilderBuilder.zTest (Runtime class dictionary)
- DebugDrawer.CubeBuilderBuilder — DECLARES_METHOD → DebugDrawer.CubeBuilderBuilder.zWrite (Runtime class dictionary)
- DebugDrawer.CubeBuilderBuilder — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawer.CubeTransformableBuilder — DECLARES_METHOD → DebugDrawer.CubeTransformableBuilder.aabb (Runtime class dictionary)
- DebugDrawer.CubeTransformableBuilder — DECLARES_METHOD → DebugDrawer.CubeTransformableBuilder.colour (Runtime class dictionary)
- DebugDrawer.CubeTransformableBuilder — DECLARES_METHOD → DebugDrawer.CubeTransformableBuilder.obb (Runtime class dictionary)
- DebugDrawer.CubeTransformableBuilder — DECLARES_METHOD → DebugDrawer.CubeTransformableBuilder.position (Runtime class dictionary)
- DebugDrawer.CubeTransformableBuilder — DECLARES_METHOD → DebugDrawer.CubeTransformableBuilder.rotation (Runtime class dictionary)
- DebugDrawer.CubeTransformableBuilder — DECLARES_METHOD → DebugDrawer.CubeTransformableBuilder.scale (Runtime class dictionary)
- DebugDrawer.CubeTransformableBuilder — DECLARES_METHOD → DebugDrawer.CubeTransformableBuilder.transform (Runtime class dictionary)
- DebugDrawer.CubeTransformableBuilder — INHERITS → DebugDrawer.CubeBuilderBuilder (Runtime class __bases__)
- DebugDrawer.Cube — INHERITS → DebugDrawer.CubeTransformableBuilder (Runtime class __bases__)
- DebugDrawer.CylinderBuilderBuilder — DECLARES_METHOD → DebugDrawer.CylinderBuilderBuilder.blendMode (Runtime class dictionary)
- DebugDrawer.CylinderBuilderBuilder — DECLARES_METHOD → DebugDrawer.CylinderBuilderBuilder.doubleSided (Runtime class dictionary)
- DebugDrawer.CylinderBuilderBuilder — DECLARES_METHOD → DebugDrawer.CylinderBuilderBuilder.texture (Runtime class dictionary)
- DebugDrawer.CylinderBuilderBuilder — DECLARES_METHOD → DebugDrawer.CylinderBuilderBuilder.wireframe (Runtime class dictionary)
- DebugDrawer.CylinderBuilderBuilder — DECLARES_METHOD → DebugDrawer.CylinderBuilderBuilder.zTest (Runtime class dictionary)
- DebugDrawer.CylinderBuilderBuilder — DECLARES_METHOD → DebugDrawer.CylinderBuilderBuilder.zWrite (Runtime class dictionary)
- DebugDrawer.CylinderBuilderBuilder — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawer.CylinderTransformableBuilder — DECLARES_METHOD → DebugDrawer.CylinderTransformableBuilder.aabb (Runtime class dictionary)
- DebugDrawer.CylinderTransformableBuilder — DECLARES_METHOD → DebugDrawer.CylinderTransformableBuilder.colour (Runtime class dictionary)
- DebugDrawer.CylinderTransformableBuilder — DECLARES_METHOD → DebugDrawer.CylinderTransformableBuilder.obb (Runtime class dictionary)
- DebugDrawer.CylinderTransformableBuilder — DECLARES_METHOD → DebugDrawer.CylinderTransformableBuilder.position (Runtime class dictionary)
- DebugDrawer.CylinderTransformableBuilder — DECLARES_METHOD → DebugDrawer.CylinderTransformableBuilder.rotation (Runtime class dictionary)
- DebugDrawer.CylinderTransformableBuilder — DECLARES_METHOD → DebugDrawer.CylinderTransformableBuilder.scale (Runtime class dictionary)
- DebugDrawer.CylinderTransformableBuilder — DECLARES_METHOD → DebugDrawer.CylinderTransformableBuilder.transform (Runtime class dictionary)
- DebugDrawer.CylinderTransformableBuilder — INHERITS → DebugDrawer.CylinderBuilderBuilder (Runtime class __bases__)
- DebugDrawer.Cylinder — DECLARES_METHOD → DebugDrawer.Cylinder.endPoints (Runtime class dictionary)
- DebugDrawer.Cylinder — DECLARES_METHOD → DebugDrawer.Cylinder.height (Runtime class dictionary)
- DebugDrawer.Cylinder — DECLARES_METHOD → DebugDrawer.Cylinder.radius (Runtime class dictionary)
- DebugDrawer.Cylinder — INHERITS → DebugDrawer.CylinderTransformableBuilder (Runtime class __bases__)
- DebugDrawer.DebugDrawer — DECLARES_METHOD → DebugDrawer.DebugDrawer.axes (Runtime class dictionary)
- DebugDrawer.DebugDrawer — DECLARES_METHOD → DebugDrawer.DebugDrawer.bullet (Runtime class dictionary)
- DebugDrawer.DebugDrawer — DECLARES_METHOD → DebugDrawer.DebugDrawer.cone (Runtime class dictionary)
- DebugDrawer.DebugDrawer — DECLARES_METHOD → DebugDrawer.DebugDrawer.cube (Runtime class dictionary)
- DebugDrawer.DebugDrawer — DECLARES_METHOD → DebugDrawer.DebugDrawer.cylinder (Runtime class dictionary)
- DebugDrawer.DebugDrawer — DECLARES_METHOD → DebugDrawer.DebugDrawer.frustum (Runtime class dictionary)
- DebugDrawer.DebugDrawer — DECLARES_METHOD → DebugDrawer.DebugDrawer.label (Runtime class dictionary)
- DebugDrawer.DebugDrawer — DECLARES_METHOD → DebugDrawer.DebugDrawer.line (Runtime class dictionary)
- DebugDrawer.DebugDrawer — DECLARES_METHOD → DebugDrawer.DebugDrawer.rect2D (Runtime class dictionary)
- DebugDrawer.DebugDrawer — DECLARES_METHOD → DebugDrawer.DebugDrawer.rgbCube (Runtime class dictionary)
- DebugDrawer.DebugDrawer — DECLARES_METHOD → DebugDrawer.DebugDrawer.sector (Runtime class dictionary)
- DebugDrawer.DebugDrawer — DECLARES_METHOD → DebugDrawer.DebugDrawer.sphere (Runtime class dictionary)
- DebugDrawer.DebugDrawer — DECLARES_METHOD → DebugDrawer.DebugDrawer.star (Runtime class dictionary)
- DebugDrawer.DebugDrawer — DECLARES_METHOD → DebugDrawer.DebugDrawer.visual (Runtime class dictionary)
- DebugDrawer.DebugDrawer — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawer.FrustumBuilder — DECLARES_METHOD → DebugDrawer.FrustumBuilder.blendMode (Runtime class dictionary)
- DebugDrawer.FrustumBuilder — DECLARES_METHOD → DebugDrawer.FrustumBuilder.doubleSided (Runtime class dictionary)
- DebugDrawer.FrustumBuilder — DECLARES_METHOD → DebugDrawer.FrustumBuilder.texture (Runtime class dictionary)
- DebugDrawer.FrustumBuilder — DECLARES_METHOD → DebugDrawer.FrustumBuilder.wireframe (Runtime class dictionary)
- DebugDrawer.FrustumBuilder — DECLARES_METHOD → DebugDrawer.FrustumBuilder.zTest (Runtime class dictionary)
- DebugDrawer.FrustumBuilder — DECLARES_METHOD → DebugDrawer.FrustumBuilder.zWrite (Runtime class dictionary)
- DebugDrawer.FrustumBuilder — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawer.Frustum — DECLARES_METHOD → DebugDrawer.Frustum.colour (Runtime class dictionary)
- DebugDrawer.Frustum — DECLARES_METHOD → DebugDrawer.Frustum.frustum (Runtime class dictionary)
- DebugDrawer.Frustum — DECLARES_METHOD → DebugDrawer.Frustum.width (Runtime class dictionary)
- DebugDrawer.Frustum — INHERITS → DebugDrawer.FrustumBuilder (Runtime class __bases__)
- DebugDrawer.LabelBuilder — DECLARES_METHOD → DebugDrawer.LabelBuilder.blendMode (Runtime class dictionary)
- DebugDrawer.LabelBuilder — DECLARES_METHOD → DebugDrawer.LabelBuilder.doubleSided (Runtime class dictionary)
- DebugDrawer.LabelBuilder — DECLARES_METHOD → DebugDrawer.LabelBuilder.texture (Runtime class dictionary)
- DebugDrawer.LabelBuilder — DECLARES_METHOD → DebugDrawer.LabelBuilder.wireframe (Runtime class dictionary)
- DebugDrawer.LabelBuilder — DECLARES_METHOD → DebugDrawer.LabelBuilder.zTest (Runtime class dictionary)
- DebugDrawer.LabelBuilder — DECLARES_METHOD → DebugDrawer.LabelBuilder.zWrite (Runtime class dictionary)
- DebugDrawer.LabelBuilder — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawer.Label — DECLARES_METHOD → DebugDrawer.Label.colour (Runtime class dictionary)
- DebugDrawer.Label — DECLARES_METHOD → DebugDrawer.Label.font (Runtime class dictionary)
- DebugDrawer.Label — DECLARES_METHOD → DebugDrawer.Label.position (Runtime class dictionary)
- DebugDrawer.Label — DECLARES_METHOD → DebugDrawer.Label.text (Runtime class dictionary)
- DebugDrawer.Label — INHERITS → DebugDrawer.LabelBuilder (Runtime class __bases__)
- DebugDrawer.LineBuilder — DECLARES_METHOD → DebugDrawer.LineBuilder.blendMode (Runtime class dictionary)
- DebugDrawer.LineBuilder — DECLARES_METHOD → DebugDrawer.LineBuilder.doubleSided (Runtime class dictionary)
- DebugDrawer.LineBuilder — DECLARES_METHOD → DebugDrawer.LineBuilder.texture (Runtime class dictionary)
- DebugDrawer.LineBuilder — DECLARES_METHOD → DebugDrawer.LineBuilder.wireframe (Runtime class dictionary)
- DebugDrawer.LineBuilder — DECLARES_METHOD → DebugDrawer.LineBuilder.zTest (Runtime class dictionary)
- DebugDrawer.LineBuilder — DECLARES_METHOD → DebugDrawer.LineBuilder.zWrite (Runtime class dictionary)
- DebugDrawer.LineBuilder — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawer.Line — DECLARES_METHOD → DebugDrawer.Line.animationSpeed (Runtime class dictionary)
- DebugDrawer.Line — DECLARES_METHOD → DebugDrawer.Line.colour (Runtime class dictionary)
- DebugDrawer.Line — DECLARES_METHOD → DebugDrawer.Line.dashDistance (Runtime class dictionary)
- DebugDrawer.Line — DECLARES_METHOD → DebugDrawer.Line.dotDistance (Runtime class dictionary)
- DebugDrawer.Line — DECLARES_METHOD → DebugDrawer.Line.lineStripTopology (Runtime class dictionary)
- DebugDrawer.Line — DECLARES_METHOD → DebugDrawer.Line.point (Runtime class dictionary)
- DebugDrawer.Line — DECLARES_METHOD → DebugDrawer.Line.point2D (Runtime class dictionary)
- DebugDrawer.Line — DECLARES_METHOD → DebugDrawer.Line.point2DColoured (Runtime class dictionary)
- DebugDrawer.Line — DECLARES_METHOD → DebugDrawer.Line.pointColoured (Runtime class dictionary)
- DebugDrawer.Line — DECLARES_METHOD → DebugDrawer.Line.points (Runtime class dictionary)
- DebugDrawer.Line — DECLARES_METHOD → DebugDrawer.Line.points2D (Runtime class dictionary)
- DebugDrawer.Line — DECLARES_METHOD → DebugDrawer.Line.points2DColoured (Runtime class dictionary)
- DebugDrawer.Line — DECLARES_METHOD → DebugDrawer.Line.pointsColoured (Runtime class dictionary)
- DebugDrawer.Line — DECLARES_METHOD → DebugDrawer.Line.width (Runtime class dictionary)
- DebugDrawer.Line — INHERITS → DebugDrawer.LineBuilder (Runtime class __bases__)
- DebugDrawer.RGBCubeBuilderBuilder — DECLARES_METHOD → DebugDrawer.RGBCubeBuilderBuilder.blendMode (Runtime class dictionary)
- DebugDrawer.RGBCubeBuilderBuilder — DECLARES_METHOD → DebugDrawer.RGBCubeBuilderBuilder.doubleSided (Runtime class dictionary)
- DebugDrawer.RGBCubeBuilderBuilder — DECLARES_METHOD → DebugDrawer.RGBCubeBuilderBuilder.texture (Runtime class dictionary)
- DebugDrawer.RGBCubeBuilderBuilder — DECLARES_METHOD → DebugDrawer.RGBCubeBuilderBuilder.wireframe (Runtime class dictionary)
- DebugDrawer.RGBCubeBuilderBuilder — DECLARES_METHOD → DebugDrawer.RGBCubeBuilderBuilder.zTest (Runtime class dictionary)
- DebugDrawer.RGBCubeBuilderBuilder — DECLARES_METHOD → DebugDrawer.RGBCubeBuilderBuilder.zWrite (Runtime class dictionary)
- DebugDrawer.RGBCubeBuilderBuilder — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawer.RGBCubeTransformableBuilder — DECLARES_METHOD → DebugDrawer.RGBCubeTransformableBuilder.aabb (Runtime class dictionary)
- DebugDrawer.RGBCubeTransformableBuilder — DECLARES_METHOD → DebugDrawer.RGBCubeTransformableBuilder.colour (Runtime class dictionary)
- DebugDrawer.RGBCubeTransformableBuilder — DECLARES_METHOD → DebugDrawer.RGBCubeTransformableBuilder.obb (Runtime class dictionary)
- DebugDrawer.RGBCubeTransformableBuilder — DECLARES_METHOD → DebugDrawer.RGBCubeTransformableBuilder.position (Runtime class dictionary)
- DebugDrawer.RGBCubeTransformableBuilder — DECLARES_METHOD → DebugDrawer.RGBCubeTransformableBuilder.rotation (Runtime class dictionary)
- DebugDrawer.RGBCubeTransformableBuilder — DECLARES_METHOD → DebugDrawer.RGBCubeTransformableBuilder.scale (Runtime class dictionary)
- DebugDrawer.RGBCubeTransformableBuilder — DECLARES_METHOD → DebugDrawer.RGBCubeTransformableBuilder.transform (Runtime class dictionary)
- DebugDrawer.RGBCubeTransformableBuilder — INHERITS → DebugDrawer.RGBCubeBuilderBuilder (Runtime class __bases__)
- DebugDrawer.RGBCube — INHERITS → DebugDrawer.RGBCubeTransformableBuilder (Runtime class __bases__)
- DebugDrawer.Rect2DBuilder — DECLARES_METHOD → DebugDrawer.Rect2DBuilder.blendMode (Runtime class dictionary)
- DebugDrawer.Rect2DBuilder — DECLARES_METHOD → DebugDrawer.Rect2DBuilder.doubleSided (Runtime class dictionary)
- DebugDrawer.Rect2DBuilder — DECLARES_METHOD → DebugDrawer.Rect2DBuilder.texture (Runtime class dictionary)
- DebugDrawer.Rect2DBuilder — DECLARES_METHOD → DebugDrawer.Rect2DBuilder.wireframe (Runtime class dictionary)
- DebugDrawer.Rect2DBuilder — DECLARES_METHOD → DebugDrawer.Rect2DBuilder.zTest (Runtime class dictionary)
- DebugDrawer.Rect2DBuilder — DECLARES_METHOD → DebugDrawer.Rect2DBuilder.zWrite (Runtime class dictionary)
- DebugDrawer.Rect2DBuilder — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawer.Rect2D — DECLARES_METHOD → DebugDrawer.Rect2D.depth (Runtime class dictionary)
- DebugDrawer.Rect2D — DECLARES_METHOD → DebugDrawer.Rect2D.p1 (Runtime class dictionary)
- DebugDrawer.Rect2D — DECLARES_METHOD → DebugDrawer.Rect2D.p2 (Runtime class dictionary)
- DebugDrawer.Rect2D — DECLARES_METHOD → DebugDrawer.Rect2D.solidColour (Runtime class dictionary)
- DebugDrawer.Rect2D — DECLARES_METHOD → DebugDrawer.Rect2D.strokeColour (Runtime class dictionary)
- DebugDrawer.Rect2D — DECLARES_METHOD → DebugDrawer.Rect2D.strokeWidth (Runtime class dictionary)
- DebugDrawer.Rect2D — INHERITS → DebugDrawer.Rect2DBuilder (Runtime class __bases__)
- DebugDrawer.SectorBuilder — DECLARES_METHOD → DebugDrawer.SectorBuilder.blendMode (Runtime class dictionary)
- DebugDrawer.SectorBuilder — DECLARES_METHOD → DebugDrawer.SectorBuilder.doubleSided (Runtime class dictionary)
- DebugDrawer.SectorBuilder — DECLARES_METHOD → DebugDrawer.SectorBuilder.texture (Runtime class dictionary)
- DebugDrawer.SectorBuilder — DECLARES_METHOD → DebugDrawer.SectorBuilder.wireframe (Runtime class dictionary)
- DebugDrawer.SectorBuilder — DECLARES_METHOD → DebugDrawer.SectorBuilder.zTest (Runtime class dictionary)
- DebugDrawer.SectorBuilder — DECLARES_METHOD → DebugDrawer.SectorBuilder.zWrite (Runtime class dictionary)
- DebugDrawer.SectorBuilder — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawer.Sector — DECLARES_METHOD → DebugDrawer.Sector.angles (Runtime class dictionary)
- DebugDrawer.Sector — DECLARES_METHOD → DebugDrawer.Sector.colour (Runtime class dictionary)
- DebugDrawer.Sector — DECLARES_METHOD → DebugDrawer.Sector.position (Runtime class dictionary)
- DebugDrawer.Sector — DECLARES_METHOD → DebugDrawer.Sector.radius (Runtime class dictionary)
- DebugDrawer.Sector — INHERITS → DebugDrawer.SectorBuilder (Runtime class __bases__)
- DebugDrawer.SphereBuilderBuilder — DECLARES_METHOD → DebugDrawer.SphereBuilderBuilder.blendMode (Runtime class dictionary)
- DebugDrawer.SphereBuilderBuilder — DECLARES_METHOD → DebugDrawer.SphereBuilderBuilder.doubleSided (Runtime class dictionary)
- DebugDrawer.SphereBuilderBuilder — DECLARES_METHOD → DebugDrawer.SphereBuilderBuilder.texture (Runtime class dictionary)
- DebugDrawer.SphereBuilderBuilder — DECLARES_METHOD → DebugDrawer.SphereBuilderBuilder.wireframe (Runtime class dictionary)
- DebugDrawer.SphereBuilderBuilder — DECLARES_METHOD → DebugDrawer.SphereBuilderBuilder.zTest (Runtime class dictionary)
- DebugDrawer.SphereBuilderBuilder — DECLARES_METHOD → DebugDrawer.SphereBuilderBuilder.zWrite (Runtime class dictionary)
- DebugDrawer.SphereBuilderBuilder — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawer.SphereTransformableBuilder — DECLARES_METHOD → DebugDrawer.SphereTransformableBuilder.aabb (Runtime class dictionary)
- DebugDrawer.SphereTransformableBuilder — DECLARES_METHOD → DebugDrawer.SphereTransformableBuilder.colour (Runtime class dictionary)
- DebugDrawer.SphereTransformableBuilder — DECLARES_METHOD → DebugDrawer.SphereTransformableBuilder.obb (Runtime class dictionary)
- DebugDrawer.SphereTransformableBuilder — DECLARES_METHOD → DebugDrawer.SphereTransformableBuilder.position (Runtime class dictionary)
- DebugDrawer.SphereTransformableBuilder — DECLARES_METHOD → DebugDrawer.SphereTransformableBuilder.rotation (Runtime class dictionary)
- DebugDrawer.SphereTransformableBuilder — DECLARES_METHOD → DebugDrawer.SphereTransformableBuilder.scale (Runtime class dictionary)
- DebugDrawer.SphereTransformableBuilder — DECLARES_METHOD → DebugDrawer.SphereTransformableBuilder.transform (Runtime class dictionary)
- DebugDrawer.SphereTransformableBuilder — INHERITS → DebugDrawer.SphereBuilderBuilder (Runtime class __bases__)
- DebugDrawer.Sphere — DECLARES_METHOD → DebugDrawer.Sphere.radius (Runtime class dictionary)
- DebugDrawer.Sphere — INHERITS → DebugDrawer.SphereTransformableBuilder (Runtime class __bases__)
- DebugDrawer.StarBuilder — DECLARES_METHOD → DebugDrawer.StarBuilder.blendMode (Runtime class dictionary)
- DebugDrawer.StarBuilder — DECLARES_METHOD → DebugDrawer.StarBuilder.doubleSided (Runtime class dictionary)
- DebugDrawer.StarBuilder — DECLARES_METHOD → DebugDrawer.StarBuilder.texture (Runtime class dictionary)
- DebugDrawer.StarBuilder — DECLARES_METHOD → DebugDrawer.StarBuilder.wireframe (Runtime class dictionary)
- DebugDrawer.StarBuilder — DECLARES_METHOD → DebugDrawer.StarBuilder.zTest (Runtime class dictionary)
- DebugDrawer.StarBuilder — DECLARES_METHOD → DebugDrawer.StarBuilder.zWrite (Runtime class dictionary)
- DebugDrawer.StarBuilder — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawer.Star — DECLARES_METHOD → DebugDrawer.Star.centerColour (Runtime class dictionary)
- DebugDrawer.Star — DECLARES_METHOD → DebugDrawer.Star.edgeColour (Runtime class dictionary)
- DebugDrawer.Star — DECLARES_METHOD → DebugDrawer.Star.position (Runtime class dictionary)
- DebugDrawer.Star — DECLARES_METHOD → DebugDrawer.Star.radius (Runtime class dictionary)
- DebugDrawer.Star — INHERITS → DebugDrawer.StarBuilder (Runtime class __bases__)
- DebugDrawer.VisualBuilderBuilderBuilder — DECLARES_METHOD → DebugDrawer.VisualBuilderBuilderBuilder.blendMode (Runtime class dictionary)
- DebugDrawer.VisualBuilderBuilderBuilder — DECLARES_METHOD → DebugDrawer.VisualBuilderBuilderBuilder.doubleSided (Runtime class dictionary)
- DebugDrawer.VisualBuilderBuilderBuilder — DECLARES_METHOD → DebugDrawer.VisualBuilderBuilderBuilder.texture (Runtime class dictionary)
- DebugDrawer.VisualBuilderBuilderBuilder — DECLARES_METHOD → DebugDrawer.VisualBuilderBuilderBuilder.wireframe (Runtime class dictionary)
- DebugDrawer.VisualBuilderBuilderBuilder — DECLARES_METHOD → DebugDrawer.VisualBuilderBuilderBuilder.zTest (Runtime class dictionary)
- DebugDrawer.VisualBuilderBuilderBuilder — DECLARES_METHOD → DebugDrawer.VisualBuilderBuilderBuilder.zWrite (Runtime class dictionary)
- DebugDrawer.VisualBuilderBuilderBuilder — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawer.VisualBuilderTransformableBuilder — DECLARES_METHOD → DebugDrawer.VisualBuilderTransformableBuilder.aabb (Runtime class dictionary)
- DebugDrawer.VisualBuilderTransformableBuilder — DECLARES_METHOD → DebugDrawer.VisualBuilderTransformableBuilder.colour (Runtime class dictionary)
- DebugDrawer.VisualBuilderTransformableBuilder — DECLARES_METHOD → DebugDrawer.VisualBuilderTransformableBuilder.obb (Runtime class dictionary)
- DebugDrawer.VisualBuilderTransformableBuilder — DECLARES_METHOD → DebugDrawer.VisualBuilderTransformableBuilder.position (Runtime class dictionary)
- DebugDrawer.VisualBuilderTransformableBuilder — DECLARES_METHOD → DebugDrawer.VisualBuilderTransformableBuilder.rotation (Runtime class dictionary)
- DebugDrawer.VisualBuilderTransformableBuilder — DECLARES_METHOD → DebugDrawer.VisualBuilderTransformableBuilder.scale (Runtime class dictionary)
- DebugDrawer.VisualBuilderTransformableBuilder — DECLARES_METHOD → DebugDrawer.VisualBuilderTransformableBuilder.transform (Runtime class dictionary)
- DebugDrawer.VisualBuilderTransformableBuilder — INHERITS → DebugDrawer.VisualBuilderBuilderBuilder (Runtime class __bases__)
- DebugDrawer.VisualBuilder — DECLARES_METHOD → DebugDrawer.VisualBuilder.visual (Runtime class dictionary)
- DebugDrawer.VisualBuilder — INHERITS → DebugDrawer.VisualBuilderTransformableBuilder (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:09Z | runtime_introspection | Read-only REPL inventory: 239 symbols and 235 relationships.
