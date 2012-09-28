![Class diagram for cameras](http://thothbot.github.com/parallax/static/wiki/components_cameras/cameras_hierarchy.jpg)

Class diagram for cameras

#### Description ####

### Perspective Camera ###

A camera of class `PerspectiveCamera`  emulates the human eye: objects farther away appear smaller in size. Perspective camera projections are natural in situations where you want to imitate how objects appear to a human observer.

![Perspective Camera](http://thothbot.github.com/parallax/static/wiki/components_cameras/perspective_camera.jpg)

### Orthographic Camera ###

In contrast to perspective cameras, cameras of class `OrthographicCamera` produce parallel projections, with no distortions for distance. Orthographic cameras are useful for precise design work, where visual distortions would interfere with exact measurement.

![Orthographic Camera](http://thothbot.github.com/parallax/static/wiki/components_cameras/orthographic_camera.jpg)

### Cube Camera ###

Cube camera used for rendering cube maps.