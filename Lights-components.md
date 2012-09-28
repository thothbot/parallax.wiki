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