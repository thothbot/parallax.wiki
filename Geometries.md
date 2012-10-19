# Built-in Geometries

> Here are described how to use built-in geometries. 
> All examples are for the complex constructors. Simple constructors are available
> also. More documentation see in the [[API Reference|http://thothbot.github.com/parallax/docs]]

## Circle
[[http://thothbot.github.com/parallax/static/docs/circle.gif]]

```java
// In this example will be drawn a full circle. 
CircleGeometry geometry = new CircleGeometry(
    50    // Sets the starting size for circle.
    30,   // The number of segments of a circle. The more segments 
          // a circle contains, the smoother its contour will be.
    0,    // Start angle.
    Math.PI * 2.0   // The length of the angle. 
);
```

## Plane
[[http://thothbot.github.com/parallax/static/docs/plane.gif]]

```java
// Lets draw a square plane
PlaneGeometry geometry = new PlaneGeometry(
    10,   // Sets the width of a plane
    10,   // Sets the height of a plane
     1,   // The number of segments in a width
     1    // The number of segments in a height
);
```

## Cube
[[http://thothbot.github.com/parallax/static/docs/cube.gif]]

```java
CubeGeometry geometry = new CubeGeometry(
    10,   // Sets the width of a cube
    10,   // Sets the height of a cube
    10,   // Sets the depth of a cube
     1,   // The number of segments in a width
     1,   // The number of segments in a height
     1    // The number of segments in a depth
);
```

## Cylinder
[[http://thothbot.github.com/parallax/static/docs/cylinder.gif]]

```java
CylinderGeometry geometry = new CylinderGeometry(
    20,   // Sets the top radius.
    20,   // Sets the bottom radius.
    20,   // Sets the height of a cylinder.
    30,   // The number of segments of top and bottom circles. The more segments 
          // a circle contains, the smoother its contour will be. 
    1,    // The number of segments in a height.
    false // If true, top and bottom circles will not be drawn.
);
```

## Sphere
[[http://thothbot.github.com/parallax/static/docs/sphere.gif]]

```java
SphereGeometry geometry = new SphereGeometry(
    30,   // Sets the starting size for a sphere
    30,   // The number of segments in a width
    30,   // The number of segments in a height. The more segments 
          // a sphere contains, the smoother its contour will be.
    0,    // Start horizontal angle 
    Math.PI * 2,  // The length of the horizontal angle. 
    0,    // Start vertical angle 
    Math.PI * 2   // The length of the vertical angle. 
);
```

## Torus
[[http://thothbot.github.com/parallax/static/docs/torus.gif]]

## Torus Knot
[[http://thothbot.github.com/parallax/static/docs/torus_knot.gif]]

## Polyhedron Geometry

This is family of the following classes

### Tetrahedron
[[http://thothbot.github.com/parallax/static/docs/tetrahedron.gif]]

### Octahedron
[[http://thothbot.github.com/parallax/static/docs/octahedron.gif]]

### Icosahedron
[[http://thothbot.github.com/parallax/static/docs/icosahedron.gif]]
