# Parallax modules

Parallax divided into few modules.

[[images/modules.jpg]] 

## core



## loader

Contains API to load external 3D objects which are saved in COLLADA and three.js JSON formats.

To use three.js JSON file you should use Blender export [[script| https://github.com/mrdoob/three.js/issues/143]].

To use loaders in your project you should import this module in the GWT configuration file:

```xml

<inherits name="thothbot.parallax.loader.Loader"/>

```

JSON loader uses GWT `AutoBean`. GWT 2.4 requires to import additional java package `gwt-servlet-deps.jar` in your project.

To do this:

* Copy `gwt-servlet-deps.jar` from GWT SDK installation folder to `war/WEB-INF/lib` in your project.
* Import that `jar` into project's build path. Go to `Build path` -> `Configure Build path...` -> `Libraries` -> `Add external JARs`

## plugins

Here are different WebGL renderer plugins, which will be described separately. 

To use plugins in your project you should import necessary plugin in the GWT configuration file:

```xml

<inherits name="thothbot.parallax.plugins.postprocessing.Postprocessing"/>
<inherits name="thothbot.parallax.plugins.lensflare.LensFlare"/>
<inherits name="thothbot.parallax.plugins.sprite.Sprite"/>

```