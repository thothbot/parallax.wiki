Using textures, you can create a table with a wood grain, an orange with a dimpled, shiny surface, and a field of grass. To do so, first create wood, orange peel, and grass textures and then apply the textures to the various shape objects.

[[images/texture_hierarchy.jpg]]

Class diagram for textures

## Description

### Texture

Basic texture class, which supports the following textures:
* 2D textures
* Canvas 2D textures
* Video textures

### CubeTexture

Cube textures are a set of six two-dimensional texture images mapped onto the six faces of a cube centered at the origin. Cube maps are well suited for mapping a reflection of the environment onto an object. 

### DataTexture

Data texture is `Uint8Array` where you can set a color of each pixel.

### CompressedTexture

Supports DDS-textures.

### CompressedCubeTexture

The same as CubeTexture, but uses dds-textures