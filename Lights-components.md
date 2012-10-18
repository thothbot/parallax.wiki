![Class diagram for lights](http://thothbot.github.com/parallax/static/wiki/components_lights/lights_hierarchy.jpg)

Class diagram for lights

#### Description ####

<table border="0">
<tr>
<td>Class</td><td>Description</td><td>Figure</td><td>Example</td>

</tr><tr>

<td><code>AmbientLight</code></td>
<td>Ambient light is fixed-intensity and fixed-color light source that affects all objects in the scene equally. This type of light source is mainly used to provide the scene with a basic view of the different objects in it.</td>
<td><img src="http://thothbot.github.com/parallax/static/wiki/components_lights/ambient_light_figure.jpg" alt="Ambient light figure"/></td>
<td></td>

</tr><tr>

<td><code>HemisphereLight</code></td>
<td>Hemisphere light, see figure: a point on the top of the sphere receives illumination only from the upper hemisphere (i.e., the sky color). A point on the bottom of the sphere receives illumination only from the lower hemisphere (i.e., the ground color). A point right on the equator would receive half of its illumination from the upper hemisphere and half from the lower hemisphere (e.g., 50% sky color and 50% ground color).</td>
<td><img src="http://thothbot.github.com/parallax/static/wiki/components_lights/hemisphere_light_figure.jpg" alt="Hemisphere light figure"/></td>
<td></td>

</tr><tr>

<td><code>PointLight</code></td>
<td>Point light, like a star, radiates light equally in all directions from a given location in 3D space.</td>
<td><img src="http://thothbot.github.com/parallax/static/wiki/components_lights/point_light_figure.jpg" alt="Point light figure"/></td>
<td><img src="http://thothbot.github.com/parallax/static/wiki/components_lights/point_light_example.jpg" alt="Point light example"/></td>

</tr><tr>

<td><code>DirectionalLight</code></td>
<td>Directional light illuminates uniformly along a particular direction. Since it is infinitely far away, it has no location in 3D space.</td>
<td><img src="http://thothbot.github.com/parallax/static/wiki/components_lights/directional_light_figure.jpg" alt="Directional light figure"/></td>
<td><img src="http://thothbot.github.com/parallax/static/wiki/components_lights/directional_light_example.jpg" alt="Directional light example"/></td>

</tr><tr>

<td><code>SpotLight</code></td>
<td>Spot light illuminates from a point in space along a primary direction. Its illumination is a cone of light diverging from the light's position.</td>
<td><img src="http://thothbot.github.com/parallax/static/wiki/components_lights/spot_light_figure.jpg" alt="Spot light figure"/></td>
<td><img src="http://thothbot.github.com/parallax/static/wiki/components_lights/spot_light_example.jpg" alt="Spot light example"/></td>

</tr>
</table>

#### How to use ####

##### Ambient Light ######

```java
// Call constructor and set Ambient light color in HEX format
AmbientLight light = new AmbientLight( 0xff0000 ); 

getScene().add( light );
```

##### Hemisphere Light #####

```java
// Call constructor and set sky color and ground color
HemisphereLight light = new HemisphereLight( 0x0000ff, 0x111111 ); 

// Alternatively you can define color intensity by passing third parameter
HemisphereLight light = new HemisphereLight( 0x0000ff, 0x111111, 1.0 ); 

getScene().add( light );
```

##### Point Light #####

This light affects objects using `MeshLambertMaterial` or `MeshPhongMaterial`.

```java
// Simple light creation by passing light color only in HEX
PointLight light = new PointLight( 0xff0000 ); 

// Or alternatively you can define color intensity and 
// the lighted distance in the second and third parameter respectively
PointLight light = new PointLight( 0xff0000, 1, 100 ); 
light.getPosition().set( 50, 50, 50 ); 
getScene().add( light );
```

##### Directional Light #####

This light affects objects using `MeshLambertMaterial` or `MeshPhongMaterial`.

```java
// White directional light at half intensity shining from the top. 
// Also you can define the lighted distance in the third parameter
DirectionalLight light = new DirectionalLight( 0xffffff, 0.5 ); 
light.getPosition().set( 0, 1, 0 ); 
getScene().add( light );
```

##### SpotLight #####

This light affects objects using `MeshLambertMaterial` or `MeshPhongMaterial`.

```java
// white spotlight shining from the side, casting shadow 
SpotLight spotLight = new SpotLight( 0xffffff ); 
spotLight.getPosition().set( 100, 1000, 100 ); 
 
spotLight.setCastShadow( true );  
spotLight.setShadowMapWidth( 1024 ); 
spotLight.setShadowMapHeight( 1024 );  
spotLight.setShadowCameraNear( 500 ); 
spotLight.setShadowCameraFar( 4000 ); 
spotLight.setShadowCameraFov( 30 );  

getScene().add( spotLight );
```