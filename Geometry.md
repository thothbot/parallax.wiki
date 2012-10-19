# Geometry

`Geometry` is based class for all [[geometries]].

```java
// Here we create triangle geometry
Geometry geometry = new Geometry();

geometry.getVertices().add( new Vector3( -10, 10, 0 ) ); 
geometry.getVertices().add( new Vector3( -10, -10, 0 ) );
geometry.getVertices().add( new Vector3( 10, -10, 0 ) );  
geometry.getFaces().add( new Face3( 0, 1, 2 ) );  

geometry.computeBoundingSphere();
}
```