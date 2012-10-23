# Materials

## Mesh materials

The following materials are used by Mesh objects.

### Basic

A material for drawing geometries in a simple shaded (flat or wireframe) way.
```java
MeshBasicMaterial material = new MeshBasicMaterial();
```

The default will render as flat polygons. To draw the mesh as wireframe, simply set 

```java
material.setWireframe(true);
```

### Lambert

Lambert is a flat material type that yields a smooth look without highlights. It calculates without taking into account surface reflectivity, which gives a matte, chalk-like appearance. Lambert material is ideal for surfaces that don't have highlights: pottery, chalk, matte paint, and so forth. 

```java
MeshLambertMaterial material = new MeshLambertMaterial();
```

### Phong

The Phong material type takes into account the surface curvature, amount of light, and camera angle to get accurate shading and highlights. The algorithm results in tight highlights that are excellent for polished shiny surfaces, such as plastic, porcelain, and glazed ceramic.

```java
MeshPhongMaterial material = new MeshPhongMaterial();
```